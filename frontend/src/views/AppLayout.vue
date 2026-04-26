<template>
  <div class="app-layout">
    <aside class="sidebar" :class="{ collapsed: isCollapsed }">
      <div class="logo" @click="toggleSidebar">
        <div class="logo-icon">
          <el-icon :size="24"><School /></el-icon>
        </div>
        <transition name="fade">
          <span v-if="!isCollapsed" class="logo-text">教学助手</span>
        </transition>
      </div>

      <nav class="nav-menu">
        <router-link
          v-for="item in menuItems"
          :key="item.path"
          :to="item.path"
          class="nav-item"
          :class="{ active: isActive(item.path) }"
        >
          <el-icon :size="20">
            <component :is="item.icon" />
          </el-icon>
          <transition name="fade">
            <span v-if="!isCollapsed" class="nav-text">{{ item.label }}</span>
          </transition>
        </router-link>
      </nav>

      <div class="sidebar-footer">
        <div class="user-info" v-if="!isCollapsed">
          <el-avatar :size="36" class="user-avatar">
            <el-icon><User /></el-icon>
          </el-avatar>
          <div class="user-detail">
            <span class="user-name">教师用户</span>
            <span class="user-role">欢迎使用</span>
          </div>
        </div>
      </div>
    </aside>

    <main class="main-content" :class="{ expanded: isCollapsed }">
      <header class="header">
        <div class="header-left">
          <el-breadcrumb separator="/">
            <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
            <el-breadcrumb-item v-if="route.meta.title">{{ route.meta.title }}</el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        <div class="header-right">
          <ThemeToggle />
          <el-tooltip content="帮助文档" placement="bottom">
            <el-button circle class="header-btn">
              <el-icon><QuestionFilled /></el-icon>
            </el-button>
          </el-tooltip>
          <el-tooltip content="设置" placement="bottom">
            <el-button circle class="header-btn" @click="navigateTo('/user')">
              <el-icon><Setting /></el-icon>
            </el-button>
          </el-tooltip>
        </div>
      </header>

      <div class="content-wrapper">
        <router-view v-slot="{ Component, route }">
          <transition name="page" mode="out-in">
            <component :is="Component" :key="route.fullPath" />
          </transition>
        </router-view>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  HomeFilled,
  Edit,
  List,
  Ticket,
  DataAnalysis,
  Bell,
  UserFilled,
  User,
  School,
  QuestionFilled,
  Setting,
  Clock
} from '@element-plus/icons-vue'

import ThemeToggle from '@/components/ThemeToggle.vue'

const route = useRoute()
const router = useRouter()

const isCollapsed = ref(false)

const menuItems = [
  { path: '/home', label: '首页', icon: HomeFilled },
  { path: '/lesson', label: '教案生成', icon: Edit },
  { path: '/lesson/history', label: '教案历史', icon: Clock },
  { path: '/exercise', label: '习题练习', icon: List },
  { path: '/exercise/history', label: '习题历史', icon: Clock },
  { path: '/homework', label: '作业批改', icon: Ticket },
  { path: '/homework/history', label: '作业历史', icon: Clock },
  { path: '/student', label: '学生管理', icon: User },
  { path: '/analysis', label: '学情分析', icon: DataAnalysis },
  { path: '/notifications', label: '通知中心', icon: Bell },
  { path: '/user', label: '个人中心', icon: UserFilled }
]

const toggleSidebar = () => {
  isCollapsed.value = !isCollapsed.value
}

const isActive = (path: string) => {
  if (path === '/home') {
    return route.path === '/home' || route.path === '/'
  }
  return route.path === path
}

const navigateTo = (path: string) => {
  router.push(path)
}

const handleBeforeEnter = (el: Element) => {
  (el as HTMLElement).style.opacity = '0'
  (el as HTMLElement).style.transform = 'translateY(10px)'
}

const handleEnter = (el: Element, done: () => void) => {
  requestAnimationFrame(() => {
    (el as HTMLElement).style.transition = 'all 0.25s ease-out'
    (el as HTMLElement).style.opacity = '1'
    (el as HTMLElement).style.transform = 'translateY(0)'
    setTimeout(done, 250)
  })
}

const handleLeave = (el: Element, done: () => void) => {
  (el as HTMLElement).style.transition = 'all 0.2s ease-in'
  (el as HTMLElement).style.opacity = '0'
  (el as HTMLElement).style.transform = 'translateY(-10px)'
  setTimeout(done, 200)
}
</script>

<style scoped lang="scss">
@import '@/assets/styles/variables.scss';

.app-layout {
  display: flex;
  min-height: 100vh;
  background: var(--color-bg-page);
}

.sidebar {
  width: 260px;
  background: #ffffff;
  display: flex;
  flex-direction: column;
  transition: width var(--transition-slow);
  position: fixed;
  height: 100vh;
  z-index: 100;
  box-shadow: 2px 0 8px rgba(0, 0, 0, 0.05);
  
  &.collapsed {
    width: 72px;
  }
}

.logo {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  padding: var(--spacing-lg);
  cursor: pointer;
  border-bottom: 1px solid #e5e7eb;
}

.logo-icon {
  width: 40px;
  height: 40px;
  background: var(--gradient-primary);
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  flex-shrink: 0;
}

.logo-text {
  font-size: var(--font-size-lg);
  font-weight: 700;
  color: #1f2937;
  white-space: nowrap;
}

.nav-menu {
  flex: 1;
  padding: var(--spacing-md);
  display: flex;
  flex-direction: column;
  gap: var(--spacing-xs);
  overflow-y: auto;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  padding: var(--spacing-md);
  border-radius: var(--radius-md);
  color: #6b7280;
  text-decoration: none;
  transition: all var(--transition-base);
  position: relative;
  overflow: hidden;

  &::before {
    content: '';
    position: absolute;
    left: 0;
    top: 50%;
    transform: translateY(-50%);
    width: 3px;
    height: 0;
    background: var(--color-primary);
    border-radius: 0 2px 2px 0;
    transition: height var(--transition-base);
  }

  &:hover {
    background: #f3f4f6;
    color: #1f2937;
  }

  &.active {
    background: #e0f2fe;
    color: var(--color-primary);

    &::before {
      height: 24px;
    }

    .el-icon {
      color: var(--color-primary);
    }
  }

  .el-icon {
    flex-shrink: 0;
  }

  .nav-text {
    white-space: nowrap;
    font-size: var(--font-size-sm);
  }
}

.sidebar-footer {
  padding: var(--spacing-md);
  border-top: 1px solid #e5e7eb;
}

.user-info {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  padding: var(--spacing-sm);
}

.user-avatar {
  background: var(--color-primary);
  flex-shrink: 0;
}

.user-detail {
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.user-name {
  color: #1f2937;
  font-size: var(--font-size-sm);
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.user-role {
  color: #9ca3af;
  font-size: var(--font-size-xs);
}

.main-content {
  flex: 1;
  margin-left: 260px;
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  transition: margin-left var(--transition-slow);

  &.expanded {
    margin-left: 72px;
  }
}

.header {
  height: 64px;
  padding: 0 var(--spacing-xl);
  background: var(--color-bg-card);
  border-bottom: 1px solid var(--color-border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: sticky;
  top: 0;
  z-index: 50;
}

.header-left {
  display: flex;
  align-items: center;
}

.header-right {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
}

.header-btn {
  border: none;
  background: transparent;
  
  &:hover {
    background: var(--color-bg-secondary);
  }
}

.content-wrapper {
  flex: 1;
  padding: var(--spacing-lg);
  overflow-y: auto;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity var(--transition-base);
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.page-enter-active,
.page-leave-active {
  transition: all 0.25s ease-out;
}

.page-enter-from {
  opacity: 0;
  transform: translateY(10px);
}

.page-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

@media (max-width: 768px) {
  .sidebar {
    transform: translateX(-100%);
    
    &.collapsed {
      transform: translateX(0);
      width: 72px;
    }
  }
  
  .main-content {
    margin-left: 0;
    
    &.expanded {
      margin-left: 72px;
    }
  }
}
</style>
