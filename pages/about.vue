<template>
    <div class="flex flex-1 flex-col">
        <section aria-labelledby="about-title" class="mx-auto flex w-full max-w-6xl flex-1 flex-col justify-center px-5 py-12 sm:px-8 sm:py-16">
            <div class="grid w-full gap-10 lg:grid-cols-[minmax(0,1fr)_minmax(18rem,0.7fr)] lg:items-center lg:gap-20">
                <div>
                    <h1 id="about-title" class="sr-only">About Denys Menfredy</h1>
                    <p class="max-w-xl text-balance font-display text-2xl font-medium leading-snug tracking-tight text-ink dark:text-paper sm:text-3xl lg:text-4xl">
                        I'm a full-stack AI software engineer with around five years of experience building web applications, backend services, and AI products. I work primarily with Python and TypeScript.
                    </p>
                </div>

                <div class="w-full max-w-xs justify-self-center sm:max-w-sm lg:max-w-md lg:justify-self-end">
                    <div class="border border-rule bg-paper-deep p-2 dark:border-night-rule dark:bg-night-surface">
                        <NuxtImg
                            src="/img/me.jpeg"
                            alt="Denys Menfredy"
                            width="720"
                            height="900"
                            class="aspect-[4/5] w-full object-cover object-center"
                        />
                    </div>
                </div>
            </div>

            <div class="mt-12 border-t border-rule pt-6 dark:border-night-rule">
                <h2 class="font-mono text-[10px] uppercase tracking-[0.18em] text-muted dark:text-night-muted">
                    Skills
                </h2>
                <dl class="mt-5 grid gap-x-8 gap-y-5 sm:grid-cols-2 lg:grid-cols-3">
                    <div v-for="skill in skills" :key="skill.area">
                        <dt class="font-mono text-[10px] uppercase tracking-[0.14em] text-muted dark:text-night-muted">{{ skill.area }}</dt>
                        <dd class="mt-1 text-sm leading-6 text-ink dark:text-paper">{{ skill.items }}</dd>
                    </div>
                </dl>
            </div>
        </section>
    </div>
</template>

<script setup lang="ts">
import { skills } from '~/utils/profile'

useSeoMeta({
    title: 'About',
    description: 'Denys Menfredy is a full-stack AI software engineer with around five years of experience building web applications, backend services, and AI products.',
    ogTitle: 'About Denys Menfredy',
    ogDescription: 'Full-stack AI software engineer building web applications, backend services, and AI products.',
})
</script>
