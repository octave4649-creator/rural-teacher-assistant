<template>
  <el-dialog
    v-model="dialogVisible"
    title="键盘快捷键"
    width="500px"
    append-to-body
  >
    <div class="shortcuts-container">
      <div class="shortcut-section">
        <h4>导航快捷键</h4>
        <div class="shortcut-list">
          <div class="shortcut-item" v-for="item in navigationShortcuts" :key="item.key">
            <span class="shortcut-key">
              <kbd>{{ item.key }}</kbd>
            </span>
            <span class="shortcut-desc">{{ item.description }}</span>
          </div>
        </div>
      </div>

      <div class="shortcut-section">
        <h4>常用快捷键</h4>
        <div class="shortcut-list">
          <div class="shortcut-item">
            <span class="shortcut-key">
              <kbd>Ctrl</kbd> + <kbd>B</kbd>
            </span>
            <span class="shortcut-desc">后退</span>
          </div>
          <div class="shortcut-item">
            <span class="shortcut-key">
              <kbd>Ctrl</kbd> + <kbd>F</kbd>
            </span>
            <span class="shortcut-desc">聚焦搜索</span>
          </div>
          <div class="shortcut-item">
            <span class="shortcut-key">
              <kbd>Esc</kbd>
            </span>
            <span class="shortcut-desc">关闭弹窗</span>
          </div>
        </div>
      </div>
    </div>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const dialogVisible = ref(false)

const navigationShortcuts = [
  { key: 'H', description: '返回首页' },
  { key: 'L', description: '教案生成' },
  { key: 'E', description: '习题练习' },
  { key: 'W', description: '作业批改' },
  { key: 'A', description: '学情分析' },
  { key: 'N', description: '通知中心' },
  { key: 'U', description: '个人中心' }
]

const open = () => {
  dialogVisible.value = true
}

defineExpose({ open })
</script>

<style scoped lang="scss">
.shortcuts-container {
  padding: 10px 0;
}

.shortcut-section {
  margin-bottom: 24px;

  h4 {
    margin: 0 0 12px;
    font-size: 14px;
    font-weight: 600;
    color: var(--color-text-primary);
  }

  &:last-child {
    margin-bottom: 0;
  }
}

.shortcut-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.shortcut-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 12px;
  background: var(--color-bg-secondary);
  border-radius: 6px;
}

.shortcut-key {
  display: flex;
  align-items: center;
  gap: 4px;

  kbd {
    display: inline-block;
    padding: 4px 8px;
    font-size: 12px;
    font-family: inherit;
    background: var(--color-bg-card);
    border: 1px solid var(--color-border);
    border-radius: 4px;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
  }
}

.shortcut-desc {
  font-size: 13px;
  color: var(--color-text-secondary);
}
</style>
