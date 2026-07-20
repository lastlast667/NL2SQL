<template>
  <div></div>
</template>

<script lang="ts" setup>
import { ref, onMounted } from 'vue'

const props = withDefaults(
  defineProps<{
    loading?: boolean
    jsname?: string
  }>(),
  {
    loading: false,
    jsname: '',
  }
)
const emit = defineEmits<{
  'update:loading': [value: boolean]
  'switchTab': [name: string]
}>()

const showLoading = ref(props.loading)

const updateLoading = (val: boolean, _timeout?: number) => {
  showLoading.value = val
  emit('update:loading', val)
}

onMounted(() => {
  updateLoading(false, 100)
})
</script>
