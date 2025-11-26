<script setup>
import { ref } from 'vue';
import { Sparkles, Github } from 'lucide-vue-next';
import InputSection from './components/InputSection.vue';
import ResultsSection from './components/ResultsSection.vue';
import { generateContent } from './services/api';

const results = ref(null);
const isLoading = ref(false);
const error = ref(null);

const handleGenerate = async (text, mode) => {
  isLoading.value = true;
  results.value = null;
  error.value = null;
  
  try {
    const data = await generateContent(text, mode);
    results.value = data;
  } catch (err) {
    console.error("Generation failed:", err);
    error.value = err.message || "Failed to connect to the AI. Is the backend running?";
  } finally {
    isLoading.value = false;
  }
};
</script>

<template>
  <div class="min-h-screen bg-slate-50 text-slate-900 font-sans selection:bg-indigo-100 selection:text-indigo-900">
    <!-- Header -->
    <header class="fixed top-0 w-full bg-white/80 backdrop-blur-md border-b border-slate-200 z-50">
      <div class="max-w-6xl mx-auto px-6 h-16 flex items-center justify-between">
        <div class="flex items-center gap-2">
          <div class="bg-indigo-600 p-1.5 rounded-lg">
            <Sparkles class="w-5 h-5 text-white" />
          </div>
          <span class="font-bold text-xl tracking-tight">QuickNotes AI</span>
        </div>
        <a href="https://github.com/sreenathyadavk/" class="text-slate-500 hover:text-slate-900 transition-colors">
          <Github class="w-5 h-5" />
        </a>
      </div>
    </header>

    <!-- Main Content -->
    <main class="pt-32 pb-20">
      <!-- Error Banner -->
      <div v-if="error" class="max-w-4xl mx-auto px-6 mb-6">
        <div class="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg flex items-center gap-2">
          <span class="font-bold">Error:</span> {{ error }}
        </div>
      </div>

      <InputSection @generate="handleGenerate" :isLoading="isLoading" />
      
      <Transition name="slide-up">
        <div v-if="results">
          <ResultsSection :results="results" />
        </div>
      </Transition>
    </main>

    <!-- Footer -->
    <footer class="border-t border-slate-200 bg-white py-8 mt-auto">
      <div class="max-w-6xl mx-auto px-6 text-center text-slate-400 text-sm">
        <p>© 2024 QuickNotes AI. Crafted for students and professionals.</p>
      </div>
    </footer>
  </div>
</template>

<style scoped>
.slide-up-enter-active,
.slide-up-leave-active {
  transition: all 0.6s ease-out;
}

.slide-up-enter-from {
  opacity: 0;
  transform: translateY(40px);
}

.slide-up-leave-to {
  opacity: 0;
  transform: translateY(20px);
}
</style>
