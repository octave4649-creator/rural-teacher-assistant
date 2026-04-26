import { ref, computed, Ref } from 'vue'
import type { FormInstance, FormRules } from 'element-plus'

interface ValidationRule {
  type: 'required' | 'email' | 'phone' | 'custom'
  message: string
  validator?: (value: any) => boolean
  trigger?: 'blur' | 'change' | 'input'
}

interface FieldConfig {
  field: string
  label: string
  rules: ValidationRule[]
}

export function useFormValidation(formRef: Ref<FormInstance | undefined>) {
  const errors = ref<Record<string, string>>({})
  const isValidating = ref(false)

  const validateField = async (field: string): Promise<boolean> => {
    if (!formRef.value) return false
    
    try {
      await formRef.value.validateField(field)
      delete errors.value[field]
      return true
    } catch (err: any) {
      if (err.errors && err.errors[0]) {
        errors.value[field] = err.errors[0].message
      }
      return false
    }
  }

  const validateAll = async (): Promise<boolean> => {
    if (!formRef.value) return false
    
    isValidating.value = true
    try {
      await formRef.value.validate()
      errors.value = {}
      return true
    } catch (err: any) {
      if (err.errors) {
        err.errors.forEach((error: any) => {
          const field = error.field || error.property
          if (field) {
            errors.value[field] = error.message
          }
        })
      }
      return false
    } finally {
      isValidating.value = false
    }
  }

  const clearErrors = (field?: string) => {
    if (field) {
      delete errors.value[field]
    } else {
      errors.value = {}
    }
    formRef.value?.clearValidate(field)
  }

  const setErrors = (newErrors: Record<string, string>) => {
    errors.value = { ...errors.value, ...newErrors }
  }

  return {
    errors,
    isValidating,
    validateField,
    validateAll,
    clearErrors,
    setErrors
  }
}

export function createValidationRules(config: FieldConfig[]): FormRules {
  const rules: FormRules = {}

  config.forEach(({ field, rules: fieldRules }) => {
    rules[field] = fieldRules.map(rule => {
      const baseRule: any = {
        trigger: rule.trigger || 'blur'
      }

      switch (rule.type) {
        case 'required':
          baseRule.required = true
          baseRule.message = rule.message
          break
        case 'email':
          baseRule.type = 'email'
          baseRule.message = rule.message
          break
        case 'phone':
          baseRule.pattern = /^1[3-9]\d{9}$/
          baseRule.message = rule.message
          break
        case 'custom':
          baseRule.validator = (_rule, value, callback) => {
            if (rule.validator) {
              const isValid = rule.validator(value)
              if (isValid) {
                callback()
              } else {
                callback(new Error(rule.message))
              }
            } else {
              callback()
            }
          }
          break
      }

      return baseRule
    })
  })

  return rules
}

export const commonValidationRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度在 3 到 20 个字符', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码长度不能少于 6 位', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱地址', trigger: 'blur' },
    { type: 'email', message: '请输入有效的邮箱地址', trigger: 'blur' }
  ],
  phone: [
    { required: true, message: '请输入手机号码', trigger: 'blur' },
    { pattern: /^1[3-9]\d{9}$/, message: '请输入有效的手机号码', trigger: 'blur' }
  ],
  required: (fieldName: string) => [
    { required: true, message: `请输入${fieldName}`, trigger: 'blur' }
  ],
  range: (min: number, max: number, fieldName: string = '值') => [
    { type: 'number', min, max, message: `${fieldName}应在${min}到${max}之间`, trigger: 'change' }
  ]
}
