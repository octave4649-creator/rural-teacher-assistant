<template>
  <div class="empty-state" :class="[type]">
    <div class="empty-icon">
      <el-icon :size="iconSize"><component :is="icon" /></el-icon>
    </div>
    <div class="empty-title">{{ title }}</div>
    <div class="empty-description" v-if="description">{{ description }}</div>
    <div class="empty-action" v-if="$slots.action || actionText">
      <slot name="action">
        <el-button :type="buttonType" @click="handleAction">
          {{ actionText }}
        </el-button>
      </slot>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { 
  FolderOpened, 
  Document, 
  Search, 
  Warning, 
  User, 
  Bell,
  ShoppingCart,
  Star
} from '@element-plus/icons-vue'

interface Props {
  type?: 'default' | 'search' | 'document' | 'permission' | 'cart' | 'favorite' | 'notification'
  title?: string
  description?: string
  actionText?: string
  buttonType?: 'primary' | 'success' | 'warning' | 'danger' | 'info' | 'default'
}

const props = withDefaults(defineProps<Props>(), {
  type: 'default',
  title: '暂无数据',
  description: '',
  actionText: '',
  buttonType: 'primary'
})

const emit = defineEmits(['action'])

const iconMap: Record<string, any> = {
  default: FolderOpened,
  search: Search,
  document: Document,
  permission: Warning,
  cart: ShoppingCart,
  favorite: Star,
  notification: Bell,
  user: User
}

const icon = computed(() => iconMap[props.type] || FolderOpened)

const iconSize = computed(() => {
  const sizeMap = {
    default: 64,
    search: 48,
    document: 64,
    permission: 48,
    cart: 64,
    favorite: 64,
    notification: 64
  }
  return sizeMap[props.type] || 64
})

const titleMap: Record<string, string> = {
  default: '暂无数据',
  search: '未找到搜索结果',
  document: '暂无文档',
  permission: '无访问权限',
  cart: '购物车为空',
  favorite: '暂无收藏',
  notification: '暂无通知'
}

const computedTitle = computed(() => {
  return props.title || titleMap[props.type] || '暂无数据'
})

const handleAction = () => {
  emit('action')
}
</script>

<style scoped lang="scss">
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  text-align: center;

  .empty-icon {
    margin-bottom: 20px;
    color: var(--color-text-tertiary, #c0c4cc);
  }

  .empty-title {
    font-size: 16px;
    font-weight: 500;
    color: var(--color-text-primary, #303133);
    margin-bottom: 8px;
  }

  .empty-description {
    font-size: 14px;
    color: var(--color-text-secondary, #909399);
    max-width: 300px;
    margin-bottom: 20px;
    line-height: 1.6;
  }

  .empty-action {
    margin-top: 8px;
  }

  &.search {
    .empty-icon {
      color: var(--color-primary, #409eff);
    }
  }

  &.permission {
    .empty-icon {
      color: var(--color-warning, #e6a23c);
    }
  }

  &.notification {
    .empty-icon {
      color: var(--color-info, #909399);
    }
  }
}
</style>
