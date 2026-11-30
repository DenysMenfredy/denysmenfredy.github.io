<template>
    <NuxtLayout>
        <section class="mx-auto flex min-h-[70vh] max-w-3xl flex-col items-start justify-center px-5 py-16 sm:px-8">
            <p class="text-sm font-medium text-pine dark:text-mint">{{ error.statusCode }}</p>
            <h1 class="mt-3 font-display text-5xl tracking-tight text-ink dark:text-paper sm:text-6xl">
                {{ error.statusCode === 404 ? 'This page does not exist.' : 'Something went wrong.' }}
            </h1>
            <p class="mt-4 max-w-lg text-lg leading-8 text-moss dark:text-night-moss">
                {{ error.statusCode === 404
                    ? 'The page may have moved, or the link may be wrong.'
                    : 'The page could not be loaded. Try again from the home page.' }}
            </p>
            <div class="mt-8 flex flex-wrap items-center gap-x-6 gap-y-3 text-sm font-medium">
                <button type="button" class="text-ink underline decoration-rule underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint" @click="clearError({ redirect: '/' })">Back home</button>
                <button type="button" class="text-ink underline decoration-rule underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint" @click="clearError({ redirect: '/blog' })">Read the blog</button>
            </div>
        </section>
    </NuxtLayout>
</template>

<script setup lang="ts">
const props = defineProps<{ error: NuxtError }>()

useHead({
    title: computed(() => props.error.statusCode === 404 ? 'Page not found' : 'Something went wrong')
})
</script>
