<template>
    <header class="max-w-3xl">
        <p v-if="eyebrow" class="text-sm font-medium text-pine dark:text-mint">{{ eyebrow }}</p>
        <h2 class="mt-2 text-balance font-display text-4xl tracking-tight text-ink dark:text-paper sm:text-5xl">{{ title }}</h2>
        <p v-if="description" class="mt-4 max-w-2xl text-base leading-7 text-moss dark:text-night-moss">{{ description }}</p>
    </header>
</template>

<script setup lang="ts">
defineProps<{
    eyebrow?: string
    title: string
    description?: string
}>()
</script>
