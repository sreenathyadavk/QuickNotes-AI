<script setup>
import { ref } from 'vue';
import { Sparkles, MessageCircleQuestion } from 'lucide-vue-next';

const props = defineProps({
  isLoading: Boolean
});

const emit = defineEmits(['generate']);

const inputText = ref('');
const mode = ref('summarize'); // 'summarize' or 'question'

const handleSubmit = () => {
  if (!inputText.value.trim() || props.isLoading) return;
  emit('generate', inputText.value, mode.value);
};
</script>

<template>
  <div class="max-w-4xl mx-auto px-6 py-12 text-center">
    <div class="animate-fade-in-up">
      <h1 class="text-5xl font-bold tracking-tight text-slate-900 mb-6">
        Turn Chaos into <span class="text-indigo-600">Clarity</span>
      </h1>
      <p class="text-lg text-slate-600 mb-10 max-w-2xl mx-auto">
        Paste your messy notes, long articles, or study materials below. 
        We'll extract the gold and organize it for you instantly.
      </p>
    </div>

    <div class="relative group animate-fade-in-up delay-200">
      <div class="absolute -inset-1 bg-gradient-to-r from-indigo-500 to-purple-600 rounded-2xl blur opacity-25 group-hover:opacity-50 transition duration-1000 group-hover:duration-200"></div>
      <div class="relative bg-white rounded-xl shadow-xl border border-slate-100 overflow-hidden">
      <!-- Mode Toggle -->
      <div class="flex border-b border-slate-100">
        <button 
          @click="mode = 'summarize'"
          class="flex-1 py-3 text-sm font-medium transition-colors flex items-center justify-center gap-2"
          :class="mode === 'summarize' ? 'bg-indigo-50 text-indigo-600 border-b-2 border-indigo-600' : 'text-slate-500 hover:bg-slate-50'"
        >
          <Sparkles class="w-4 h-4" /> Summarize
        </button>
        <button 
          @click="mode = 'question'"
          class="flex-1 py-3 text-sm font-medium transition-colors flex items-center justify-center gap-2"
          :class="mode === 'question' ? 'bg-indigo-50 text-indigo-600 border-b-2 border-indigo-600' : 'text-slate-500 hover:bg-slate-50'"
        >
          <MessageCircleQuestion class="w-4 h-4" /> Ask Question
        </button>
      </div>

      <div class="p-1">
        <textarea 
          v-model="inputText"
          :placeholder="mode === 'summarize' ? 'Paste your notes, article, or text here...' : 'Ask a question...'"
          class="w-full h-48 p-6 resize-none focus:outline-none text-slate-700 text-lg placeholder:text-slate-300"
        ></textarea>
      </div>
      <div class="px-6 pb-6 flex justify-end">
        <button 
          @click="handleSubmit"
          :disabled="!inputText.trim() || isLoading"
          class="bg-indigo-600 hover:bg-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed text-white px-8 py-3 rounded-xl font-medium transition-all transform active:scale-95 flex items-center gap-2 shadow-lg shadow-indigo-200"
        >
          <Sparkles v-if="isLoading" class="w-5 h-5 animate-spin" />
          <span v-else>{{ mode === 'summarize' ? 'Summarize' : 'Ask Question' }}</span>
        </button>
      </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.animate-fade-in-up {
  animation: fadeInUp 0.6s ease-out forwards;
  opacity: 0;
  transform: translateY(20px);
}

.delay-200 {
  animation-delay: 0.2s;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
