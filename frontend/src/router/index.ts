import { createRouter, createWebHistory } from 'vue-router'
import type { RouteRecordRaw } from 'vue-router'
import { useUserStore } from '@/stores/user'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    redirect: '/home'
  },
  {
    path: '/home',
    name: 'Home',
    component: () => import(/* webpackChunkName: "layout" */ '@/views/AppLayout.vue'),
    meta: { requiresAuth: false },
    children: [
      {
        path: '',
        name: 'HomeMain',
        component: () => import(/* webpackChunkName: "home" */ '@/views/home/Home.vue'),
        meta: { title: '首页', requiresAuth: true }
      }
    ]
  },
  {
    path: '/lesson',
    component: () => import(/* webpackChunkName: "layout" */ '@/views/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'LessonPlan',
        component: () => import(/* webpackChunkName: "lesson" */ '@/views/lesson/LessonPlan.vue'),
        meta: { title: '教案生成', requiresAuth: true, permission: 'lesson:create' }
      },
      {
        path: 'history',
        name: 'LessonHistory',
        component: () => import(/* webpackChunkName: "lesson" */ '@/views/lesson/LessonHistory.vue'),
        meta: { title: '教案历史', requiresAuth: true, permission: 'lesson:list' }
      }
    ]
  },
  {
    path: '/exercise',
    component: () => import(/* webpackChunkName: "layout" */ '@/views/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'Exercise',
        component: () => import(/* webpackChunkName: "exercise" */ '@/views/exercise/ExerciseList.vue'),
        meta: { title: '习题生成', requiresAuth: true, permission: 'exercise:create' }
      },
      {
        path: 'history',
        name: 'ExerciseHistory',
        component: () => import(/* webpackChunkName: "exercise" */ '@/views/exercise/ExerciseHistory.vue'),
        meta: { title: '习题历史', requiresAuth: true, permission: 'exercise:list' }
      }
    ]
  },
  {
    path: '/homework',
    component: () => import(/* webpackChunkName: "layout" */ '@/views/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'HomeworkCorrection',
        component: () => import(/* webpackChunkName: "homework" */ '@/views/homework/HomeworkCorrection.vue'),
        meta: { title: '作业批改', requiresAuth: true, permission: 'homework:correct' }
      },
      {
        path: 'history',
        name: 'HomeworkHistory',
        component: () => import(/* webpackChunkName: "homework" */ '@/views/homework/HomeworkHistory.vue'),
        meta: { title: '作业历史', requiresAuth: true, permission: 'homework:list' }
      }
    ]
  },
  {
    path: '/analysis',
    component: () => import(/* webpackChunkName: "layout" */ '@/views/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'LearningAnalytics',
        component: () => import(/* webpackChunkName: "analysis" */ '@/views/analysis/LearningAnalytics.vue'),
        meta: { title: '学情分析', requiresAuth: true, permission: 'analysis:view' }
      }
    ]
  },
  {
    path: '/student',
    component: () => import(/* webpackChunkName: "layout" */ '@/views/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'StudentList',
        component: () => import(/* webpackChunkName: "student" */ '@/views/student/StudentList.vue'),
        meta: { title: '学生管理', requiresAuth: true, permission: 'student:list' }
      }
    ]
  },
  {
    path: '/user',
    component: () => import(/* webpackChunkName: "layout" */ '@/views/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'UserCenter',
        component: () => import(/* webpackChunkName: "user" */ '@/views/user/UserCenter.vue'),
        meta: { title: '个人中心', requiresAuth: true }
      }
    ]
  },
  {
    path: '/notifications',
    component: () => import(/* webpackChunkName: "layout" */ '@/views/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'Notifications',
        component: () => import(/* webpackChunkName: "notifications" */ '@/views/Notifications.vue'),
        meta: { title: '通知中心', requiresAuth: true }
      }
    ]
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/home'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach(async (to, _from, next) => {
  if (to.meta.title) {
    document.title = `${to.meta.title} - 乡村教师教学助手`
  }

  if (to.meta.layout === 'blank') {
    return next()
  }

  next()
})

export default router
