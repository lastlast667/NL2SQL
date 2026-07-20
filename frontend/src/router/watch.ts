import { useCache } from '@/utils/useCache'
import { useAppearanceStoreWithOut } from '@/stores/appearance'
import { useUserStore } from '@/stores/user'
import type { Router } from 'vue-router'
import { generateDynamicRouters } from './dynamic'
import { toLoginPage } from '@/utils/utils'

const appearanceStore = useAppearanceStoreWithOut()
const userStore = useUserStore()
const { wsCache } = useCache()
const whiteList = ['/login', '/admin-login']

export const watchRouter = (router: Router) => {
  router.beforeEach(async (to: any, _from: any, next: any) => {
    await appearanceStore.setAppearance()
    if (to.path.startsWith('/login') && userStore.getUid) {
      next(to?.query?.redirect || '/')
      return
    }
    const token = wsCache.get('user.token')
    if (whiteList.includes(to.path)) {
      next()
      return
    }
    if (!token) {
      next(toLoginPage(to.fullPath))
      return
    }
    if (!userStore.getUid) {
      await userStore.info()
      generateDynamicRouters(router)
    }
    if (to.path === '/' || accessCrossPermission(to)) {
      next('/chat')
      return
    }
    if (to.path === '/login' || to.path === '/admin-login') {
      next('/chat')
    } else {
      next()
    }
  })
}

const accessCrossPermission = (to: any) => {
  if (!to?.path) return false
  return (
    (to.path.startsWith('/system') && !userStore.isAdmin) ||
    (to.path.startsWith('/set') && !userStore.isSpaceAdmin) ||
    isWsAdminRouter(to)
  )
}

const isWsAdminRouter = (to?: any) => {
  const wsAdminRouterList = ['/ds/index']
  return wsAdminRouterList.some((item: string) => to?.path?.startsWith(item))
}
