<template>
  <div class="home-page">
    <DashboardStats />
  </div>
</template>

<script setup lang="ts">
import DashboardStats from '@/components/DashboardStats.vue'
</script>

<style scoped lang="scss">
@import '@/assets/styles/variables.scss';

.home-page {
  max-width: 1400px;
  margin: 0 auto;
}
</style>
