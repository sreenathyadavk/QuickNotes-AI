<script setup>
import { ref } from 'vue';
import { ChevronLeft, ChevronRight, RotateCw } from 'lucide-vue-next';

const props = defineProps({
  cards: {
    type: Array,
    required: true
  }
});

const currentIndex = ref(0);
const isFlipped = ref(false);

const handleNext = () => {
  isFlipped.value = false;
  setTimeout(() => {
    currentIndex.value = (currentIndex.value + 1) % props.cards.length;
  }, 200);
};

const handlePrev = () => {
  isFlipped.value = false;
  setTimeout(() => {
    currentIndex.value = (currentIndex.value - 1 + props.cards.length) % props.cards.length;
  }, 200);
};

const handleFlip = () => {
  isFlipped.value = !isFlipped.value;
};
</script>

<template>
  <div class="w-full max-w-2xl mx-auto">
    <div class="relative h-64 w-full perspective-1000 group cursor-pointer" @click="handleFlip">
      <div
        class="w-full h-full relative preserve-3d transition-all duration-500 ease-out-back"
        :class="{ 'rotate-y-180': isFlipped }"
      >
        <!-- Front -->
        <div class="absolute inset-0 backface-hidden bg-white rounded-2xl shadow-xl p-8 flex flex-col items-center justify-center text-center border border-slate-100">
          <span class="absolute top-4 left-4 text-xs font-bold text-indigo-500 tracking-wider uppercase">Question</span>
          <p class="text-xl font-medium text-slate-800">{{ cards[currentIndex].question }}</p>
          <div class="absolute bottom-4 text-slate-400 text-sm flex items-center gap-1">
            <RotateCw class="w-3 h-3" /> Click to flip
          </div>
        </div>

        <!-- Back -->
        <div 
          class="absolute inset-0 backface-hidden bg-gradient-to-br from-indigo-600 to-purple-700 rounded-2xl shadow-xl p-8 flex flex-col items-center justify-center text-center text-white rotate-y-180"
        >
          <span class="absolute top-4 left-4 text-xs font-bold text-white/50 tracking-wider uppercase">Answer</span>
          <p class="text-xl font-medium">{{ cards[currentIndex].answer }}</p>
        </div>
      </div>
    </div>

    <div class="flex justify-between items-center mt-6 px-4">
      <button 
        @click.stop="handlePrev"
        class="p-2 rounded-full hover:bg-slate-100 text-slate-500 transition-colors"
      >
        <ChevronLeft class="w-6 h-6" />
      </button>
      <span class="text-sm font-medium text-slate-400">
        {{ currentIndex + 1 }} / {{ cards.length }}
      </span>
      <button 
        @click.stop="handleNext"
        class="p-2 rounded-full hover:bg-slate-100 text-slate-500 transition-colors"
      >
        <ChevronRight class="w-6 h-6" />
      </button>
    </div>
  </div>
</template>

<style scoped>
.perspective-1000 {
  perspective: 1000px;
}

.preserve-3d {
  transform-style: preserve-3d;
}

.backface-hidden {
  backface-visibility: hidden;
}

.rotate-y-180 {
  transform: rotateY(180deg);
}

/* Custom easing to mimic the spring feel slightly */
.ease-out-back {
  transition-timing-function: cubic-bezier(0.34, 1.56, 0.64, 1);
}
</style>
