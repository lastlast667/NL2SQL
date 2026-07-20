// 辅助功能已移除，保留为桩模块以保持 Chat 组件兼容
import { defineStore } from 'pinia'
import { store } from './index'

export const AssistantStore = defineStore('assistant', {
  state: () => ({
    id: '',
    token: '',
    assistant: false,
    type: 0,
    certificate: '',
    online: false,
    pageEmbedded: false,
    history: true,
    hostOrigin: '',
    autoDs: false,
    requestPromiseMap: new Map<string, any>(),
    peddingStatus: 0,
    certificateTime: 0,
  }),
  getters: {
    getToken: (state) => state.token,
    getAssistant: (state) => state.assistant,
    getEmbedded: () => false,
    getType: (state) => state.type,
    getCertificate: (state) => state.certificate,
    getOnline: (state) => state.online,
    getHostOrigin: (state) => state.hostOrigin,
    getAutoDs: (state) => state.autoDs,
    getHistory: (state) => state.history,
    getFlag: () => '',
  },
  actions: {
    setToken() {},
    setAssistant() {},
    setType() {},
    setCertificate() {},
    setPageEmbedded() {},
    setHistory() {},
    setHostOrigin() {},
    setAutoDs() {},
    setOnline() {},
    setId() {},
    setChat() {
      return Promise.resolve(null)
    },
    refreshCertificate() {
      return Promise.resolve('')
    },
    resolveCertificate() {},
  },
})

export const useAssistantStore = () => {
  return AssistantStore(store)
}
