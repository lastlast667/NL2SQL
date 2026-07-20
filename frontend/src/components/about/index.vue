<script lang="ts" setup>
import { ref, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { request } from '@/utils/request'
const dialogVisible = ref(false)
const { t } = useI18n()
const build = ref('')

onMounted(() => {
  request.get('/system/version').then((res: any) => {
    build.value = res?.version || 'v1.0.0'
  }).catch(() => {
    build.value = 'v1.0.0'
  })
})

const open = () => {
  dialogVisible.value = true
}

defineExpose({
  open,
})
</script>

<template>
  <el-dialog
    v-model="dialogVisible"
    :title="t('about.title')"
    width="500px"
    modal-class="about-dialog"
  >
    <div class="content">
      <div class="item">
        <div class="label">{{ $t('about.version_num') }}</div>
        <div class="value">{{ build }}</div>
      </div>
    </div>
  </el-dialog>
</template>

<style lang="less">
.about-dialog {
  .content {
    padding: 24px 40px;
    .item {
      font-size: 16px;
      font-style: normal;
      font-weight: 400;
      line-height: 24px;
      margin-bottom: 16px;
      display: flex;
      .label {
        color: #646a73;
        width: 160px;
      }
      .value {
        margin-left: 24px;
        max-width: 448px;
      }
    }
  }
}
</style>
