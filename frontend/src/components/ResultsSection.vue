<script setup>
import { ref } from 'vue';
import { MessageCircleQuestion, FileText, List, Table, Layers } from 'lucide-vue-next';
import Flashcards from './Flashcards.vue';

defineProps({
  results: {
    type: Object,
    required: true
  }
});

const activeTab = ref('summary');

const tabs = [
  { id: 'summary', label: 'Summary', icon: FileText },
  { id: 'keyPoints', label: 'Key Points', icon: List },
  { id: 'cheatSheet', label: 'Cheat Sheet', icon: Table },
  { id: 'flashcards', label: 'Flashcards', icon: Layers }
];
</script>

<template>
  <section class="max-w-4xl mx-auto px-6 pb-20">
    <!-- Answer Card (Question Mode) -->
    <div v-if="results.answer" class="bg-white rounded-2xl shadow-xl border border-slate-100 p-8 animate-fade-in">
      <h3 class="text-xl font-bold text-slate-900 mb-4 flex items-center gap-2">
        <MessageCircleQuestion class="w-6 h-6 text-indigo-600" />
        Answer
      </h3>
      <p class="text-slate-700 leading-relaxed text-lg">{{ results.answer }}</p>
    </div>

    <!-- Summary Tabs (Summarize Mode) -->
    <div v-else class="bg-white rounded-2xl shadow-xl border border-slate-100 overflow-hidden">
      <div class="flex border-b border-slate-100 overflow-x-auto">
        <button 
          v-for="tab in tabs" 
          :key="tab.id"
          @click="activeTab = tab.id"
          class="px-6 py-4 text-sm font-medium transition-colors whitespace-nowrap flex items-center gap-2"
          :class="activeTab === tab.id ? 'text-indigo-600 border-b-2 border-indigo-600 bg-indigo-50/50' : 'text-slate-500 hover:text-slate-900 hover:bg-slate-50'"
        >
          <component :is="tab.icon" class="w-4 h-4" />
          {{ tab.label }}
        </button>
      </div>

      <div class="p-8 min-h-[400px]">
        <Transition name="fade" mode="out-in">
          <div v-if="activeTab === 'summary'" key="summary">
            <h3 class="text-lg font-bold text-slate-900 mb-4">Summary</h3>
            <p class="text-slate-700 leading-relaxed">{{ results.summary }}</p>
          </div>

          <div v-else-if="activeTab === 'keyPoints'" key="keyPoints">
            <h3 class="text-lg font-bold text-slate-900 mb-4">Key Points</h3>
            <ul class="space-y-3">
              <li v-for="(point, index) in results.keyPoints" :key="index" class="flex items-start gap-3">
                <span class="flex-shrink-0 w-6 h-6 rounded-full bg-indigo-100 text-indigo-600 flex items-center justify-center text-xs font-bold mt-0.5">{{ index + 1 }}</span>
                <span class="text-slate-700">{{ point }}</span>
              </li>
            </ul>
          </div>

          <div v-else-if="activeTab === 'cheatSheet'" key="cheatSheet">
            <h3 class="text-lg font-bold text-slate-900 mb-4">Cheat Sheet</h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div v-for="(def, term) in results.cheatSheet" :key="term" class="p-4 rounded-xl bg-slate-50 border border-slate-100">
                <span class="block font-bold text-slate-900 mb-1">{{ term }}</span>
                <span class="text-sm text-slate-600">{{ def }}</span>
              </div>
            </div>
          </div>

          <div v-else-if="activeTab === 'flashcards'" key="flashcards">
            <Flashcards :cards="results.flashcards" />
          </div>
        </Transition>
      </div>
    </div>
  </section>
</template>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
