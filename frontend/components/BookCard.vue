<script setup>
const props = defineProps({
  book: { type: Object, required: true }
})

// 親（index.vue）に削除を伝える合図
const emit = defineEmits(['delete'])
</script>

<template>
  <div class="bg-white rounded-xl shadow-lg p-6 mb-6 border-b-4 border-blue-500 relative">
    <div class="flex justify-between items-start mb-2">
      <h2 class="text-2xl font-bold text-gray-800">{{ book.title }}</h2>
      
      <div class="flex items-center gap-3">
        <button 
          @click="emit('delete', book.id)"
          class="text-gray-400 hover:text-red-500 transition-colors leading-none"
          title="削除"
        >
          <span class="text-xl">🗑️</span>
        </button>
        
        <span class="bg-red-100 text-red-600 text-xs font-bold px-2 py-1 rounded">
          ★ {{ book.rating || 4 }}
        </span>
      </div>
    </div>

    <p class="text-blue-600 font-medium mb-4 text-sm">著者: {{ book.author }}</p>
    <div class="bg-blue-50 p-4 rounded-lg italic text-gray-700 text-sm leading-relaxed">
      " {{ book.review }} "
    </div>
  </div>
</template>
