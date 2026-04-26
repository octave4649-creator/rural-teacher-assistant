<template>
  <el-dropdown trigger="click" @command="handleCommand">
    <el-tooltip :content="tooltipContent" placement="bottom">
      <el-button circle class="header-btn theme-toggle">
        <el-icon v-if="themeMode === 'light'"><Sunny /></el-icon>
        <el-icon v-else-if="themeMode === 'dark'"><Moon /></el-icon>
        <el-icon v-else><Monitor /></el-icon>
      </el-button>
    </el-tooltip>
    <template #dropdown>
      <el-dropdown-menu>
        <el-dropdown-item :command="'light'" :class="{ active: themeMode === 'light' }">
          <el-icon><Sunny /></el-icon>
          <span>浅色模式</span>
        </el-dropdown-item>
        <el-dropdown-item :command="'dark'" :class="{ active: themeMode === 'dark' }">
          <el-icon><Moon /></el-icon>
          <span>深色模式</span>
        </el-dropdown-item>
        <el-dropdown-item :command="'auto'" :class="{ active: themeMode === 'auto' }">
          <el-icon><Monitor /></el-icon>
          <span>跟随系统</span>
        </el-dropdown-item>
      </el-dropdown-menu>
    </template>
  </el-dropdown>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { Sunny, Moon, Monitor } from '@element-plus/icons-vue'
import { useTheme } from '@/composables/useTheme'

const { mode, setMode } = useTheme()

const themeMode = computed(() => mode.value)

const tooltipContent = computed(() => {
  switch (mode.value) {
    case 'light': return '浅色模式'
    case 'dark': return '深色模式'
    case 'auto': return '跟随系统'
    default: return '切换主题'
  }
})

const handleCommand = (command: string) => {
  setMode(command as 'light' | 'dark' | 'auto')
}
</script>

<style scoped lang="scss">
.theme-toggle {
  transition: all 0.3s ease;
  
  &:hover {
    transform: scale(1.1);
  }
}

:deep(.el-dropdown-menu__item) {
  display: flex;
  align-items: center;
  gap: 8px;
  
  &.active {
    color: var(--color-primary);
    background-color: var(--color-primary-lighter, #e6f7ff);
  }
}
</style>
