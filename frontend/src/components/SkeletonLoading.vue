<template>
  <div class="skeleton-wrapper">
    <div v-if="loading" class="skeleton-container" :class="[variant, { 'animate': animate }]">
      <div v-if="variant === 'card'" class="skeleton-card">
        <div class="skeleton-header"></div>
        <div class="skeleton-body">
          <div class="skeleton-line" style="width: 80%"></div>
          <div class="skeleton-line" style="width: 60%"></div>
          <div class="skeleton-line" style="width: 70%"></div>
        </div>
      </div>
      
      <div v-else-if="variant === 'table'" class="skeleton-table">
        <div class="skeleton-thead">
          <div v-for="i in columnCount" :key="i" class="skeleton-th"></div>
        </div>
        <div v-for="row in rowCount" :key="row" class="skeleton-row">
          <div v-for="col in columnCount" :key="col" class="skeleton-cell"></div>
        </div>
      </div>
      
      <div v-else-if="variant === 'list'" class="skeleton-list">
        <div v-for="i in rowCount" :key="i" class="skeleton-item">
          <div class="skeleton-avatar"></div>
          <div class="skeleton-content">
            <div class="skeleton-line" style="width: 40%"></div>
            <div class="skeleton-line" style="width: 70%"></div>
          </div>
        </div>
      </div>
      
      <div v-else class="skeleton-text">
        <div v-for="i in rowCount" :key="i" class="skeleton-line" :style="{ width: getRandomWidth(i) }"></div>
      </div>
    </div>
    
    <slot v-else></slot>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  loading?: boolean
  variant?: 'text' | 'card' | 'table' | 'list'
  rowCount?: number
  columnCount?: number
  animate?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  loading: false,
  variant: 'text',
  rowCount: 3,
  columnCount: 4,
  animate: true
})

const getRandomWidth = (index: number) => {
  const widths = ['100%', '80%', '90%', '70%', '85%', '60%']
  return widths[index % widths.length]
}
</script>

<style scoped lang="scss">
.skeleton-wrapper {
  width: 100%;
}

.skeleton-container {
  width: 100%;
  
  &.animate {
    .skeleton-line,
    .skeleton-header,
    .skeleton-cell,
    .skeleton-avatar {
      background: linear-gradient(
        90deg,
        var(--color-bg-secondary, #f0f0f0) 25%,
        var(--color-bg-tertiary, #e0e0e0) 50%,
        var(--color-bg-secondary, #f0f0f0) 75%
      );
      background-size: 200% 100%;
      animation: skeleton-loading 1.5s ease-in-out infinite;
    }
  }
}

@keyframes skeleton-loading {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}

.skeleton-card {
  background: var(--color-bg-card, #fff);
  border-radius: 8px;
  overflow: hidden;
  
  .skeleton-header {
    height: 120px;
    background: var(--color-bg-secondary, #f0f0f0);
  }
  
  .skeleton-body {
    padding: 16px;
  }
  
  .skeleton-line {
    height: 16px;
    background: var(--color-bg-secondary, #f0f0f0);
    border-radius: 4px;
    margin-bottom: 12px;
    
    &:last-child {
      margin-bottom: 0;
    }
  }
}

.skeleton-table {
  .skeleton-thead {
    display: flex;
    gap: 16px;
    padding: 12px 16px;
    background: var(--color-bg-secondary, #f5f5f5);
    
    .skeleton-th {
      flex: 1;
      height: 20px;
      background: var(--color-bg-secondary, #f0f0f0);
      border-radius: 4px;
    }
  }
  
  .skeleton-row {
    display: flex;
    gap: 16px;
    padding: 16px;
    border-bottom: 1px solid var(--color-border-light, #eee);
    
    .skeleton-cell {
      flex: 1;
      height: 20px;
      background: var(--color-bg-secondary, #f0f0f0);
      border-radius: 4px;
    }
  }
}

.skeleton-list {
  .skeleton-item {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 16px;
    border-bottom: 1px solid var(--color-border-light, #eee);
    
    .skeleton-avatar {
      width: 48px;
      height: 48px;
      border-radius: 50%;
      background: var(--color-bg-secondary, #f0f0f0);
    }
    
    .skeleton-content {
      flex: 1;
      
      .skeleton-line {
        height: 14px;
        background: var(--color-bg-secondary, #f0f0f0);
        border-radius: 4px;
        margin-bottom: 8px;
        
        &:last-child {
          margin-bottom: 0;
        }
      }
    }
  }
}

.skeleton-text {
  .skeleton-line {
    height: 16px;
    background: var(--color-bg-secondary, #f0f0f0);
    border-radius: 4px;
    margin-bottom: 12px;
    
    &:last-child {
      margin-bottom: 0;
    }
  }
}
</style>
