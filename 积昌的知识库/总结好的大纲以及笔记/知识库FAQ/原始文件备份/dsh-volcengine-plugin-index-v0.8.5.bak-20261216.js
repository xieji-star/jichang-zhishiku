/** Local DSH plugin. Reuses DSH's shipped pi-ai wire/history/image implementation. */
import { LlmAdapter, LlmError, resolveImageAttachmentAccess } from '@deepseek-ai/dsh-llm'
import { PiAiAdapter } from '@deepseek-ai/dsh-llm-pi-ai'
import { credentialRef } from '@deepseek-ai/dsh-credentials'
import { launchEnvironmentOf } from '@deepseek-ai/dsh-launch-environment'
import z from '@deepseek-ai/schemastery'
import { InMemoryCredentialStore } from '@earendil-works/pi-ai'
import { openAICompletionsApi } from '@earendil-works/pi-ai/api/openai-completions.lazy'
import { anthropicMessagesApi } from '@earendil-works/pi-ai/api/anthropic-messages.lazy'
import { openAIResponsesApi } from '@earendil-works/pi-ai/api/openai-responses.lazy'
import { DEFAULT_BASE_URL, PROVIDER } from './catalog.js'
import {createCatalog,DEFAULT_PLAN_MODELS_FILE} from './plan-catalog.js'
import {modeConfiguration} from './access-modes.js'
import { projectArkFailure } from './failure.js'
import { createOverridesLoader, DEFAULT_OVERRIDES_FILE } from './overrides.js'
import { DEFAULT_PROTOCOL, DEFAULT_MESSAGES_BASE_URL, resolveTransport, transportModel, protocolStreamOptions } from './transport.js'
import {registerUpdater} from './update-service.js'
import {KEY_REFERENCE} from './identity.js'
import {LEGACY, migrateCredential, createLegacyAdapter} from './migration.js'
import {ENDPOINT_PATTERN, normalizeEndpointBindings, endpointStreamOptions} from './endpoint-bindings.js'

export const name = 'llm-volcengine'
export const inject = ['llm', 'credentials']
const PlanProfile = z.object({
  protocol:z.union(['anthropic-messages','openai-completions','openai-responses']).default(DEFAULT_PROTOCOL),
  baseURL:z.string().default(''),messagesBaseURL:z.string().default(''),chatBaseURL:z.string().default(''),responsesBaseURL:z.string().default(''),
  apiKeyEnv:z.string().default(''),selectedModels:z.array(z.string()).default([]),
})
export const Config = z.object({
  accessMode:z.union(['paygo','agent-plan','coding-plan']).default('paygo').volatile(),
  planProfiles:z.dict(PlanProfile).default({}).volatile(),
  planModelsFile:z.string().default(DEFAULT_PLAN_MODELS_FILE).volatile(),
  baseURL: z.string().default(DEFAULT_BASE_URL).volatile(),
  protocol: z.union(['anthropic-messages','openai-completions','openai-responses']).default(DEFAULT_PROTOCOL).volatile(),
  messagesBaseURL: z.string().default(DEFAULT_MESSAGES_BASE_URL).volatile(),
  chatBaseURL: z.string().default('').volatile(),
  responsesBaseURL: z.string().default('').volatile(),
  apiKeyEnv: z.string().default(KEY_REFERENCE).volatile(),
  selectedModels: z.array(z.string()).default([]).volatile(),
  endpointBindings: z.dict(z.string().pattern(ENDPOINT_PATTERN)).default({}).volatile(),
  refreshSeconds: z.number().min(1).default(60),
  requireTools: z.boolean().default(true),
  overridesFile: z.string().default(DEFAULT_OVERRIDES_FILE).volatile(),
})

function asLlmError(error) {
  if (error instanceof LlmError || error?.name === 'AbortError' || error?.name === 'TimeoutError') return error
  return new LlmError(error?.name === 'CatalogError' ? error.message : '方舟模型目录请求失败', error?.code ?? 'CATALOG_ERROR')
}

/** Per-model defaults stay at the Harness seam; SDK owns all wire serialization. */
function modelWithDefault(info,effort){
  return effort===undefined?info:{...info,reasoning:{...info.reasoning,defaultEffort:effort}}
}

export class ArkAdapter extends LlmAdapter {
  constructor({ catalog, getCatalog, getTransport, getSelectedModels = () => [], getEndpointBindings = () => ({}), resolveKey, attachments, imageAccess, createDelegate } = {}) {
    super(); Object.assign(this, { catalog, getCatalog, getTransport, getSelectedModels, getEndpointBindings, resolveKey, attachments, imageAccess, createDelegate })
    this.current = null
  }
  providerInfo() { return { id: PROVIDER, name: '火山方舟' } }
  async delegate(signal) {
    const catalog = this.getCatalog ? this.getCatalog() : this.catalog
    let transport, bindings
    try {
      transport = this.getTransport ? this.getTransport(catalog.baseURL) : resolveTransport({baseURL:catalog.baseURL})
      bindings = normalizeEndpointBindings(this.getEndpointBindings())
    }
    catch (error) { throw asLlmError(error) }
    const transportId = JSON.stringify([transport, bindings])
    let snapshot
    try { snapshot = await catalog.get({ signal }) } catch (error) { throw asLlmError(error) }
    if (this.current?.snapshot === snapshot && this.current.transportId === transportId) return this.current
    const models = snapshot.models.map(x => transportModel(x.model,transport))
    const api = ({'anthropic-messages':anthropicMessagesApi,'openai-completions':openAICompletionsApi,'openai-responses':openAIResponsesApi})[transport.protocol]()
    const streamOptions = (options, model) => endpointStreamOptions(
      protocolStreamOptions(options,transport.protocol),
      Object.hasOwn(bindings, model.id) ? bindings[model.id] : undefined,
    )
    const piProvider = {
      id: PROVIDER, name: '火山方舟', baseUrl: transport.baseURL,
      auth: { apiKey: { name: KEY_REFERENCE, resolve: async ({ credential }) => ({ auth: { apiKey: credential?.key }, source: 'DSH credentials' }) } },
      getModels: () => models,
      stream: (model, context, options) => api.stream(model, context, streamOptions(options, model)),
      streamSimple: (model, context, options) => api.streamSimple(model, context, streamOptions(options, model)),
    }
    const profile = {
      provider: PROVIDER, displayName: piProvider.name, api: transport.protocol, baseURL: transport.baseURL,
      piProvider, modelErrors: new Map(), configuredMaxTokens: new Map(),
      streamIdleTimeoutMs: 300000, maxRequestImageBytes: 20 * 1024 * 1024,
      requestImagePixelBudget: 2048 * 2048, requestImageMaxBytes: 1024 * 1024,
      retryPolicy: { mode: 'normal', maxRetries: 5 },
    }
    const profiles = new Map([[PROVIDER, profile]])
    const config = {
      profiles: () => profiles, resolveApiKey: () => (catalog.resolveKey ?? this.resolveKey)(),
      auth: { credentials: new InMemoryCredentialStore(), authContext: { env: async () => undefined, fileExists: async () => false } },
      resolveAttachments: this.attachments, resolveImageAccess: this.imageAccess,
    }
    const adapter = this.createDelegate ? this.createDelegate(config) : new PiAiAdapter(config)
    this.current = { adapter, snapshot, transportId }; return this.current
  }
  async listModels(provider) {
    try {
      const { adapter } = await this.delegate()
      const selected = new Set(this.getSelectedModels())
      return (await adapter.listModels(provider)).filter(model => selected.has(model.id))
    } catch (error) { if (error.code === 'MISSING_CREDENTIAL') return []; throw error }
  }
  async resolveModel(provider, model, signal) {
    const { adapter, snapshot } = await this.delegate(signal)
    const effort=snapshot.models.find(entry=>entry.model.id===model)?.facts.defaultReasoningEffort
    return modelWithDefault(await adapter.resolveModel(provider,model,signal),effort)
  }
  imageRequestTarget(provider, model, image) {
    return this.current?.adapter.imageRequestTarget(provider, model, image) ?? { width: image.width, height: image.height, maxBytes: image.bytes }
  }
  async prepareCall(provider, model, signal) {
    const { adapter, snapshot } = await this.delegate(signal)
    const facts = snapshot.models.find(x => x.model.id === model)?.facts
    if (!facts) throw new LlmError('模型不在当前可用目录中', 'UNKNOWN_MODEL')
    const prepared = await adapter.prepareCall(provider, model, signal)
    return {
      model: modelWithDefault(prepared.model,facts.defaultReasoningEffort),
      stream: async function* (options) {
        if (options.tools?.length && !facts.supportsTools) throw new LlmError('模型未声明支持函数调用', 'UNSUPPORTED_TOOLS')
        const request=options.reasoningEffort==null&&facts.defaultReasoningEffort!==undefined
          ?{...options,reasoningEffort:facts.defaultReasoningEffort}:options
        for await (const chunk of prepared.stream(request)) yield projectArkFailure(chunk)
      },
    }
  }
  async *stream(options) {
    const prepared = await this.prepareCall(options.provider, options.model, options.signal)
    yield* prepared.stream(options)
  }
}

export async function apply(ctx, config) {
  await migrateCredential(ctx.credentials, credentialRef)
  registerUpdater(ctx)
  ctx.inject(['settings'], child => {
    child.effect(() => child.settings.configure({ auto: false }, ctx.fiber))
  })
  let currentConnection, currentCatalog
  const read = value => typeof value?.get === 'function' ? value.get() : value
  const effective=()=>modeConfiguration(Object.fromEntries(['accessMode','planProfiles','baseURL','protocol','messagesBaseURL','chatBaseURL','responsesBaseURL','apiKeyEnv','selectedModels','endpointBindings','overridesFile'].map(key=>[key,read(config[key])])))
  const getCatalog = () => {
    const selected=effective()
    const {baseURL,apiKeyEnv,accessMode:mode}=selected
    const overridesFile = read(config.overridesFile) || DEFAULT_OVERRIDES_FILE
    const identity = JSON.stringify([mode,baseURL, apiKeyEnv, overridesFile,read(config.planModelsFile)])
    if (identity === currentConnection) return currentCatalog
    const ref = credentialRef(apiKeyEnv)
    const resolveKey = async () => {
      const store = ctx.get('credentials')
      const key = store ? (await store.resolve(ref))?.value : launchEnvironmentOf(ctx).get(apiKeyEnv)?.value
      if (!key) throw new LlmError('未配置方舟认证，请设置 API Key 凭据引用', 'MISSING_CREDENTIAL')
      return key
    }
    currentCatalog = createCatalog({baseURL,mode,path:read(config.planModelsFile),refreshSeconds:read(config.refreshSeconds),requireTools:read(config.requireTools),loadOverrides:createOverridesLoader(overridesFile),resolveKey})
    currentConnection = identity
    return currentCatalog
  }
  const adapter = new ArkAdapter({
    getCatalog, getTransport: () => resolveTransport(effective()),
    getSelectedModels: () => effective().selectedModels,
    getEndpointBindings: () => effective().endpointBindings, attachments: () => ctx.get('attachments'),
    imageAccess: (attachments, ref) => resolveImageAttachmentAccess(attachments,
      path => ctx.get('fs')?.processPathFromHostPath(path), ref),
  })
  const registration = ctx.llm.registerAdapter([PROVIDER], adapter)
  ctx.llm.registerAdapter([LEGACY.provider], createLegacyAdapter(LlmAdapter, adapter))
  ctx.on('loader/volatile-update', () => registration.replace([PROVIDER]))
  // Reuse DSH's existing authenticated Remote and credential UI contracts.
  ctx.llm.registerModelDiscovery(name, async (_request, signal) => {
    let snapshot
    try {snapshot = await getCatalog().get({ signal, force: true })} catch(error) {throw asLlmError(error)}
    registration.replace([PROVIDER])
    return snapshot.models.map(({ model }) => ({
      id: model.id, name: model.name, contextWindow: model.contextWindow,
      maxTokens: model.maxTokens, inputModalities: model.input,
    }))
  })
  ctx.logger.info('方舟插件已注册；PayGo 使用在线目录，套餐使用本地模型目录')
}
