<template>
  <div class="user-center-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><UserFilled /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">个人中心</h1>
          <p class="page-description">管理您的个人信息和账户设置</p>
        </div>
      </div>
      <div class="header-decoration"></div>
    </div>

    <div class="content-grid">
      <div class="sidebar-menu">
        <div 
          v-for="menu in menuItems" 
          :key="menu.key"
          class="menu-item"
          :class="{ active: activeMenu === menu.key }"
          @click="activeMenu = menu.key"
        >
          <el-icon :size="20"><component :is="menu.icon" /></el-icon>
          <span>{{ menu.label }}</span>
        </div>
      </div>

      <div class="main-content">
        <transition name="fade-slide" mode="out-in">
          <el-card v-if="activeMenu === 'profile'" class="content-card" shadow="never" key="profile">
            <template #header>
              <div class="card-header">
                <span class="card-title">个人信息</span>
              </div>
            </template>
            <div class="profile-section">
              <div class="avatar-section">
                <el-avatar :size="100" class="user-avatar">
                  <el-icon :size="48"><User /></el-icon>
                </el-avatar>
                <el-button size="small" class="change-avatar-btn">更换头像</el-button>
              </div>
              
              <el-form :model="profileForm" label-width="100px" class="profile-form">
                <el-form-item label="用户名">
                  <el-input v-model="profileForm.username" />
                </el-form-item>
                <el-form-item label="姓名">
                  <el-input v-model="profileForm.name" />
                </el-form-item>
                <el-form-item label="学校">
                  <el-input v-model="profileForm.school" />
                </el-form-item>
                <el-form-item label="年级科目">
                  <el-select v-model="profileForm.subject" placeholder="选择科目" style="width: 100%">
                    <el-option label="语文" value="语文" />
                    <el-option label="数学" value="数学" />
                    <el-option label="英语" value="英语" />
                  </el-select>
                </el-form-item>
                <el-form-item label="联系电话">
                  <el-input v-model="profileForm.phone" />
                </el-form-item>
                <el-form-item label="电子邮箱">
                  <el-input v-model="profileForm.email" />
                </el-form-item>
                <el-form-item>
                  <el-button type="primary">保存修改</el-button>
                </el-form-item>
              </el-form>
            </div>
          </el-card>

          <el-card v-else-if="activeMenu === 'security'" class="content-card" shadow="never" key="security">
            <template #header>
              <div class="card-header">
                <span class="card-title">账户安全</span>
              </div>
            </template>
            <div class="security-section">
              <div class="security-item">
                <div class="security-info">
                  <el-icon :size="24"><Lock /></el-icon>
                  <div class="security-text">
                    <span class="security-title">登录密码</span>
                    <span class="security-desc">定期修改密码可以提高账户安全性</span>
                  </div>
                </div>
                <el-button>修改密码</el-button>
              </div>

              <el-divider />

              <div class="security-item">
                <div class="security-info">
                  <el-icon :size="24"><Message /></el-icon>
                  <div class="security-text">
                    <span class="security-title">绑定邮箱</span>
                    <span class="security-desc">已绑定：example@school.edu.cn</span>
                  </div>
                </div>
                <el-button>修改邮箱</el-button>
              </div>

              <el-divider />

              <div class="security-item">
                <div class="security-info">
                  <el-icon :size="24"><Phone /></el-icon>
                  <div class="security-text">
                    <span class="security-title">绑定手机</span>
                    <span class="security-desc">已绑定：138****8888</span>
                  </div>
                </div>
                <el-button>修改手机</el-button>
              </div>

              <el-divider />

              <div class="security-item">
                <div class="security-info">
                  <el-icon :size="24"><Key /></el-icon>
                  <div class="security-text">
                    <span class="security-title">两步验证</span>
                    <span class="security-desc">为您的账户添加额外的安全保护</span>
                  </div>
                </div>
                <el-switch v-model="twoFactorEnabled" />
              </div>
            </div>
          </el-card>

          <el-card v-else-if="activeMenu === 'preferences'" class="content-card" shadow="never" key="preferences">
            <template #header>
              <div class="card-header">
                <span class="card-title">偏好设置</span>
              </div>
            </template>
            <div class="preferences-section">
              <div class="preference-item">
                <div class="preference-info">
                  <span class="preference-title">主题模式</span>
                  <span class="preference-desc">选择您喜欢的外观主题</span>
                </div>
                <el-radio-group v-model="theme">
                  <el-radio-button label="light">
                    <el-icon><Sunny /></el-icon>
                    浅色
                  </el-radio-button>
                  <el-radio-button label="dark">
                    <el-icon><Moon /></el-icon>
                    深色
                  </el-radio-button>
                  <el-radio-button label="auto">
                    <el-icon><Sunrise /></el-icon>
                    跟随系统
                  </el-radio-button>
                </el-radio-group>
              </div>

              <el-divider />

              <div class="preference-item">
                <div class="preference-info">
                  <span class="preference-title">消息通知</span>
                  <span class="preference-desc">接收系统推送和邮件通知</span>
                </div>
                <el-switch v-model="notificationsEnabled" />
              </div>

              <el-divider />

              <div class="preference-item">
                <div class="preference-info">
                  <span class="preference-title">作业提醒</span>
                  <span class="preference-desc">及时提醒学生提交作业</span>
                </div>
                <el-switch v-model="homeworkReminders" />
              </div>

              <el-divider />

              <div class="preference-item">
                <div class="preference-info">
                  <span class="preference-title">AI 建议</span>
                  <span class="preference-desc">开启 AI 智能推荐功能</span>
                </div>
                <el-switch v-model="aiSuggestions" />
              </div>

              <el-divider />

              <div class="preference-item">
                <div class="preference-info">
                  <span class="preference-title">语言</span>
                  <span class="preference-desc">选择界面显示语言</span>
                </div>
                <el-select v-model="language" style="width: 150px">
                  <el-option label="简体中文" value="zh-CN" />
                  <el-option label="English" value="en-US" />
                </el-select>
              </div>

              <el-divider />

              <div class="preference-item">
                <div class="preference-info">
                  <span class="preference-title">AI API 配置</span>
                  <span class="preference-desc">配置 AI 服务 API Key（用于教案智能生成）</span>
                </div>
                <el-button type="primary" size="small" @click="showApiDialog = true">
                  <el-icon><Key /></el-icon>
                  配置
                </el-button>
              </div>
            </div>
          </el-card>

          <el-card v-else-if="activeMenu === 'usage'" class="content-card" shadow="never" key="usage">
            <template #header>
              <div class="card-header">
                <span class="card-title">使用统计</span>
              </div>
            </template>
            <div class="usage-section">
              <div class="usage-stats">
                <div class="usage-stat">
                  <div class="stat-icon">
                    <el-icon><Document /></el-icon>
                  </div>
                  <div class="stat-content">
                    <span class="stat-value">{{ usageStats.lessonPlans }}</span>
                    <span class="stat-label">生成教案</span>
                  </div>
                </div>
                <div class="usage-stat">
                  <div class="stat-icon">
                    <el-icon><List /></el-icon>
                  </div>
                  <div class="stat-content">
                    <span class="stat-value">{{ usageStats.exercises }}</span>
                    <span class="stat-label">生成习题</span>
                  </div>
                </div>
                <div class="usage-stat">
                  <div class="stat-icon">
                    <el-icon><Tickets /></el-icon>
                  </div>
                  <div class="stat-content">
                    <span class="stat-value">{{ usageStats.homework }}</span>
                    <span class="stat-label">批改作业</span>
                  </div>
                </div>
                <div class="usage-stat">
                  <div class="stat-icon">
                    <el-icon><Calendar /></el-icon>
                  </div>
                  <div class="stat-content">
                    <span class="stat-value">{{ usageStats.days }}</span>
                    <span class="stat-label">使用天数</span>
                  </div>
                </div>
              </div>

              <el-divider />

              <div class="usage-chart">
                <div class="chart-title">本月使用趋势</div>
                <div class="chart-placeholder">
                  <div class="chart-bars">
                    <div class="bar" style="height: 40%"></div>
                    <div class="bar" style="height: 65%"></div>
                    <div class="bar" style="height: 50%"></div>
                    <div class="bar" style="height: 80%"></div>
                    <div class="bar" style="height: 70%"></div>
                    <div class="bar" style="height: 90%"></div>
                    <div class="bar" style="height: 60%"></div>
                  </div>
                  <div class="chart-labels">
                    <span>周一</span>
                    <span>周二</span>
                    <span>周三</span>
                    <span>周四</span>
                    <span>周五</span>
                    <span>周六</span>
                    <span>周日</span>
                  </div>
                </div>
              </div>
            </div>
          </el-card>
        </transition>
      </div>
    </div>

    <el-dialog
      v-model="showApiDialog"
      title="AI API 配置"
      width="500px"
      :close-on-click-modal="false"
    >
      <el-form label-position="top">
        <el-form-item label="AI 服务提供商">
          <el-select v-model="apiForm.provider" style="width: 100%" @change="handleProviderChange">
            <el-option label="DeepSeek（推荐）" value="deepseek" />
            <el-option label="百度千帆（搜索增强）" value="qianfan" />
            <el-option label="OpenAI" value="openai" />
            <el-option label="Claude (Anthropic)" value="claude" />
          </el-select>
        </el-form-item>
        
        <el-form-item label="API Key" v-if="apiForm.provider === 'deepseek'">
          <el-input
            v-model="apiForm.deepseekKey"
            type="password"
            placeholder="请输入 DeepSeek API Key"
            show-password
          />
          <div class="form-tip">
            获取 API Key: <el-link type="primary" :underline="false" href="https://platform.deepseek.com/" target="_blank">DeepSeek 平台</el-link>
          </div>
        </el-form-item>

        <el-form-item label="百度千帆 API Key" v-if="apiForm.provider === 'qianfan'">
          <el-input
            v-model="apiForm.qianfanKey"
            type="password"
            placeholder="请输入百度千帆 API Key"
            show-password
          />
          <div class="form-tip">
            获取 API Key: <el-link type="primary" :underline="false" href="https://cloud.baidu.com/doc/qianfan-api/s/Hmbu8m06u" target="_blank">百度千帆平台</el-link>
          </div>
        </el-form-item>
        
        <el-form-item label="API Key" v-if="apiForm.provider === 'openai'">
          <el-input
            v-model="apiForm.openaiKey"
            type="password"
            placeholder="请输入 OpenAI API Key"
            show-password
          />
        </el-form-item>
        
        <el-form-item label="API Key" v-if="apiForm.provider === 'claude'">
          <el-input
            v-model="apiForm.claudeKey"
            type="password"
            placeholder="请输入 Claude API Key"
            show-password
          />
        </el-form-item>
        
        <el-form-item label="自定义 API 地址（可选）">
          <el-input
            v-model="apiForm.customUrl"
            placeholder="如使用代理或自建服务"
          />
        </el-form-item>
      </el-form>
      
      <template #footer>
        <el-button @click="showApiDialog = false">取消</el-button>
        <el-button type="primary" @click="saveApiConfig">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import { getAIConfig, saveAIConfig } from '@/api/settings'
import { 
  UserFilled, User, Lock, Message, Phone, Key, Document, List, 
  Tickets, Calendar, Sunny, Moon, Sunrise
} from '@element-plus/icons-vue'

const activeMenu = ref('profile')

const menuItems = [
  { key: 'profile', label: '个人信息', icon: User },
  { key: 'security', label: '账户安全', icon: Lock },
  { key: 'preferences', label: '偏好设置', icon: Setting },
  { key: 'usage', label: '使用统计', icon: DataAnalysis }
]

const profileForm = reactive({
  username: 'teacher_wang',
  name: '王老师',
  school: 'XX县XX镇中心小学',
  subject: '数学',
  phone: '138****8888',
  email: 'example@school.edu.cn'
})

const twoFactorEnabled = ref(false)
const theme = ref('light')
const notificationsEnabled = ref(true)
const homeworkReminders = ref(true)
const aiSuggestions = ref(true)
const language = ref('zh-CN')

const showApiDialog = ref(false)
const apiForm = reactive({
  provider: localStorage.getItem('ai_provider') || 'deepseek',
  deepseekKey: localStorage.getItem('deepseek_key') || '',
  qianfanKey: localStorage.getItem('qianfan_key') || '',
  openaiKey: localStorage.getItem('openai_key') || '',
  claudeKey: localStorage.getItem('claude_key') || '',
  customUrl: localStorage.getItem('custom_api_url') || ''
})

const handleProviderChange = () => {
  // 当切换提供商时，显示对应输入框
}

const saveApiConfig = async () => {
  try {
    const keyMap: Record<string, string> = {
      deepseek: apiForm.deepseekKey,
      qianfan: apiForm.qianfanKey,
      openai: apiForm.openaiKey,
      claude: apiForm.claudeKey
    }
    
    await saveAIConfig({
      provider: apiForm.provider,
      api_key: keyMap[apiForm.provider] || '',
      custom_url: apiForm.customUrl
    })
    
    localStorage.setItem('ai_provider', apiForm.provider)
    localStorage.setItem('deepseek_key', apiForm.deepseekKey)
    localStorage.setItem('qianfan_key', apiForm.qianfanKey)
    localStorage.setItem('openai_key', apiForm.openaiKey)
    localStorage.setItem('claude_key', apiForm.claudeKey)
    localStorage.setItem('custom_api_url', apiForm.customUrl)
    
    showApiDialog.value = false
    ElMessage.success('API 配置已保存到服务器')
  } catch (error) {
    localStorage.setItem('ai_provider', apiForm.provider)
    localStorage.setItem('deepseek_key', apiForm.deepseekKey)
    localStorage.setItem('openai_key', apiForm.openaiKey)
    localStorage.setItem('claude_key', apiForm.claudeKey)
    localStorage.setItem('custom_api_url', apiForm.customUrl)
    showApiDialog.value = false
    ElMessage.warning('已保存到本地（服务器保存失败）')
  }
}

const usageStats = reactive({
  lessonPlans: 45,
  exercises: 128,
  homework: 256,
  days: 30
})
</script>

<script lang="ts">
import { Setting, DataAnalysis } from '@element-plus/icons-vue'
export default {
  components: { Setting, DataAnalysis }
}
</script>

<style scoped lang="scss">
.user-center-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: var(--spacing-lg);
}

.page-header {
  position: relative;
  margin-bottom: var(--spacing-xl);
  padding: var(--spacing-xl);
  background: var(--gradient-primary);
  border-radius: var(--radius-xl);
  overflow: hidden;

  .header-content {
    position: relative;
    z-index: 1;
    display: flex;
    align-items: center;
    gap: var(--spacing-lg);
  }

  .header-icon-wrapper {
    width: 64px;
    height: 64px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(255, 255, 255, 0.2);
    border-radius: var(--radius-lg);
    color: white;
  }

  .header-text {
    .page-title {
      font-size: var(--font-size-2xl);
      font-weight: 600;
      color: white;
      margin-bottom: var(--spacing-xs);
    }

    .page-description {
      font-size: var(--font-size-sm);
      color: rgba(255, 255, 255, 0.8);
    }
  }

  .header-decoration {
    position: absolute;
    right: -50px;
    top: -50px;
    width: 200px;
    height: 200px;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 50%;
  }
}

.content-grid {
  display: grid;
  grid-template-columns: 240px 1fr;
  gap: var(--spacing-xl);

  @media (max-width: 768px) {
    grid-template-columns: 1fr;
  }
}

.sidebar-menu {
  background: var(--color-bg-card);
  border-radius: var(--radius-lg);
  padding: var(--spacing-md);
  box-shadow: var(--shadow-md);
  height: fit-content;

  .menu-item {
    display: flex;
    align-items: center;
    gap: var(--spacing-md);
    padding: var(--spacing-md);
    border-radius: var(--radius-md);
    cursor: pointer;
    transition: all var(--transition-base);
    color: var(--color-text-secondary);

    &:hover {
      background: var(--color-bg-secondary);
      color: var(--color-text-primary);
    }

    &.active {
      background: var(--color-primary-subtle);
      color: var(--color-primary);
      font-weight: 500;
    }
  }
}

.main-content {
  min-height: 500px;
}

.content-card {
  border: none;
  border-radius: var(--radius-lg);

  :deep(.el-card__header) {
    padding: var(--spacing-lg);
    background: var(--color-bg-secondary);
    border-bottom: 1px solid var(--color-border);
  }

  :deep(.el-card__body) {
    padding: var(--spacing-xl);
  }
}

.card-header {
  .card-title {
    font-size: var(--font-size-base);
    font-weight: 600;
    color: var(--color-text-primary);
  }
}

.profile-section {
  .avatar-section {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: var(--spacing-md);
    margin-bottom: var(--spacing-xl);

    .user-avatar {
      background: var(--color-primary-subtle);
      color: var(--color-primary);
    }
  }

  .profile-form {
    max-width: 500px;
  }
}

.security-section {
  .security-item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: var(--spacing-md) 0;

    .security-info {
      display: flex;
      align-items: center;
      gap: var(--spacing-md);

      .el-icon {
        color: var(--color-primary);
      }

      .security-text {
        display: flex;
        flex-direction: column;

        .security-title {
          font-size: var(--font-size-base);
          font-weight: 500;
          color: var(--color-text-primary);
        }

        .security-desc {
          font-size: var(--font-size-sm);
          color: var(--color-text-tertiary);
        }
      }
    }
  }
}

.preferences-section {
  .preference-item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: var(--spacing-md) 0;

    .preference-info {
      display: flex;
      flex-direction: column;

      .preference-title {
        font-size: var(--font-size-base);
        font-weight: 500;
        color: var(--color-text-primary);
      }

      .preference-desc {
        font-size: var(--font-size-sm);
        color: var(--color-text-tertiary);
      }
    }
  }
}

.usage-section {
  .usage-stats {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: var(--spacing-lg);

    @media (max-width: 768px) {
      grid-template-columns: repeat(2, 1fr);
    }

    .usage-stat {
      display: flex;
      align-items: center;
      gap: var(--spacing-md);
      padding: var(--spacing-lg);
      background: var(--color-bg-secondary);
      border-radius: var(--radius-lg);

      .stat-icon {
        width: 44px;
        height: 44px;
        display: flex;
        align-items: center;
        justify-content: center;
        background: var(--color-primary-subtle);
        color: var(--color-primary);
        border-radius: var(--radius-md);
        font-size: 20px;
      }

      .stat-content {
        display: flex;
        flex-direction: column;

        .stat-value {
          font-size: var(--font-size-xl);
          font-weight: 700;
          color: var(--color-text-primary);
        }

        .stat-label {
          font-size: var(--font-size-sm);
          color: var(--color-text-tertiary);
        }
      }
    }
  }

  .usage-chart {
    .chart-title {
      font-size: var(--font-size-base);
      font-weight: 600;
      color: var(--color-text-primary);
      margin-bottom: var(--spacing-lg);
    }

    .chart-placeholder {
      height: 150px;
      padding: var(--spacing-md);

      .chart-bars {
        display: flex;
        justify-content: space-around;
        align-items: flex-end;
        height: 100px;
        gap: var(--spacing-sm);

        .bar {
          flex: 1;
          max-width: 30px;
          background: var(--gradient-primary);
          border-radius: var(--radius-sm) var(--radius-sm) 0 0;
        }
      }

      .chart-labels {
        display: flex;
        justify-content: space-around;
        margin-top: var(--spacing-sm);
        font-size: var(--font-size-xs);
        color: var(--color-text-tertiary);
      }
    }
  }
}

.fade-slide-enter-active,
.fade-slide-leave-active {
  transition: all 0.3s ease;
}

.fade-slide-enter-from {
  opacity: 0;
  transform: translateX(20px);
}

.fade-slide-leave-to {
  opacity: 0;
  transform: translateX(-20px);
}

.form-tip {
  font-size: 12px;
  color: var(--color-text-tertiary);
  margin-top: 4px;
}
</style>
