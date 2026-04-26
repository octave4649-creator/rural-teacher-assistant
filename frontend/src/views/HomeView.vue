<template>
  <div class="layout-container">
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
          <el-tooltip content="帮助文档" placement="bottom">
            <el-button circle class="header-btn">
              <el-icon><QuestionFilled /></el-icon>
            </el-button>
          </el-tooltip>
          <el-tooltip content="设置" placement="bottom">
            <el-button circle class="header-btn">
              <el-icon><Setting /></el-icon>
            </el-button>
          </el-tooltip>
        </div>
      </header>

      <div class="content-wrapper">
        <router-view v-slot="{ Component }">
          <transition name="page" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  HomeFilled,
  Document,
  List,
  Reading,
  User,
  QuestionFilled,
  Setting,
  School,
  Edit,
  Clock,
  DataAnalysis,
  Ticket,
  Bell,
  UserFilled
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()

const isCollapsed = ref(false)

const menuItems = [
  { path: '/', label: '首页', icon: HomeFilled },
  { path: '/lesson', label: '教案生成', icon: Edit },
  { path: '/exercise', label: '习题练习', icon: List },
  { path: '/homework', label: '作业批改', icon: Ticket },
  { path: '/analysis', label: '学情分析', icon: DataAnalysis },
  { path: '/notifications', label: '通知中心', icon: Bell },
  { path: '/user', label: '个人中心', icon: UserFilled }
]

const handleNavigate = (path: string) => {
  router.push(path)
}

const toggleSidebar = () => {
  isCollapsed.value = !isCollapsed.value
}

const isActive = (path: string) => {
  if (path === '/') {
    return route.path === '/'
  }
  return route.path.startsWith(path)
}
</script>

<style scoped lang="scss">
@import '@/assets/styles/variables.scss';

.layout-container {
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
  transition: all var(--transition-fast);
  position: relative;
  
  &:hover {
    background: #f3f4f6;
    color: #1f2937;
  }
  
  &.active {
    background: #e0f2fe;
    color: var(--color-primary);
    box-shadow: none;
    
    &::before {
      content: '';
      position: absolute;
      left: -16px;
      top: 50%;
      transform: translateY(-50%);
      width: 4px;
      height: 24px;
      background: var(--color-primary);
      border-radius: 0 4px 4px 0;
    }
  }
}

.nav-text {
  font-size: var(--font-size-sm);
  font-weight: 500;
  white-space: nowrap;
}

.sidebar-footer {
  padding: var(--spacing-md);
  border-top: 1px solid #e5e7eb;
}

.user-info {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
}

.user-avatar {
  background: var(--gradient-primary);
  color: white;
}

.user-detail {
  display: flex;
  flex-direction: column;
}

.user-name {
  color: #1f2937;
  font-size: var(--font-size-sm);
  font-weight: 600;
}

.user-role {
  color: #9ca3af;
  font-size: var(--font-size-xs);
}

.main-content {
  flex: 1;
  margin-left: 260px;
  transition: margin-left var(--transition-slow);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  
  &.expanded {
    margin-left: 72px;
  }
}

.header {
  height: 64px;
  background: var(--color-bg-card);
  border-bottom: 1px solid var(--color-border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 var(--spacing-xl);
  position: sticky;
  top: 0;
  z-index: 50;
}

.header-left {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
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
  padding: var(--spacing-xl);
  max-width: 1400px;
  margin: 0 auto;
  width: 100%;
}

.page-enter-active,
.page-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.page-enter-from {
  opacity: 0;
  transform: translateY(10px);
}

.page-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity var(--transition-fast);
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

@media (max-width: 768px) {
  .sidebar {
    width: 72px;
  }
  
  .main-content {
    margin-left: 72px;
  }
}
</style>
