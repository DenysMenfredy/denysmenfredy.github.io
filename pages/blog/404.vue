<template>
    <section class="mx-auto flex min-h-[65vh] max-w-3xl flex-col items-start justify-center px-5 py-16 sm:px-8">
        <p class="text-sm font-medium text-pine dark:text-mint">404</p>
        <h1 class="mt-3 font-display text-5xl tracking-tight text-ink dark:text-paper sm:text-6xl">Post not found</h1>
        <p class="mt-4 max-w-lg text-lg leading-8 text-moss dark:text-night-moss">This post does not exist or may have moved.</p>
        <NuxtLink to="/blog" class="mt-8 text-sm font-medium text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint">Browse all posts</NuxtLink>
    </section>
</template>

<script setup lang="ts">
definePageMeta({
    layout: 'blog',
})

useHead({
    title: 'Post not found',
    meta: [
        { name: 'description', content: 'The blog post you are looking for could not be found.' }
    ]
})
</script>
