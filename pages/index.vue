<template>
    <div>
        <section class="mx-auto max-w-6xl px-5 pb-16 pt-14 sm:px-8 sm:pt-20 lg:pb-24 lg:pt-24">
            <div class="grid gap-12 lg:grid-cols-[minmax(0,1.15fr)_minmax(18rem,0.85fr)] lg:items-end">
                <div>
                    <p class="font-mono text-xs text-moss dark:text-night-moss">Denys Menfredy</p>
                    <p class="mt-2 flex items-center gap-2 text-sm font-medium text-moss dark:text-night-moss">
                        <span class="h-1.5 w-1.5 bg-amber" aria-hidden="true"></span>
                        Full-stack AI software engineer
                    </p>
                    <h1 class="mt-6 max-w-4xl text-balance font-display text-[clamp(3rem,6vw,5rem)] leading-[0.94] tracking-[-0.045em] text-ink dark:text-paper">
                        I build reliable AI systems and the software around them.
                    </h1>
                    <p class="mt-8 max-w-xl text-lg leading-8 text-moss dark:text-night-moss">
                        Full-stack engineer with five years of experience shipping production web applications, backend services, and applied AI. I write about RAG, evaluations, streaming, and the engineering decisions that keep AI features dependable.
                    </p>
                    <div class="mt-9 flex flex-wrap items-center gap-x-6 gap-y-3 text-sm font-medium">
                        <NuxtLink to="/blog" class="inline-flex items-center justify-center bg-pine px-5 py-3 text-paper transition-colors hover:bg-pine-deep dark:bg-mint dark:text-night dark:hover:bg-paper">Read the blog</NuxtLink>
                        <NuxtLink to="/experience" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">Explore experience</NuxtLink>
                        <a href="mailto:denys.menfredy7@gmail.com" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">Email</a>
                    </div>
                </div>

                <div class="lg:pb-2">
                    <div class="border border-rule bg-paper-deep p-2 dark:border-night-rule dark:bg-night-surface">
                        <NuxtImg src="/img/me.jpeg" alt="Denys Menfredy" width="720" height="900" class="aspect-[4/5] w-full object-cover" />
                    </div>
                    <p class="mt-3 text-xs leading-5 text-moss dark:text-night-moss">Working across the stack, from database constraints to the interface.</p>
                </div>
            </div>
        </section>

        <section class="border-t border-rule dark:border-night-rule">
            <div class="mx-auto max-w-6xl px-5 py-14 sm:px-8 sm:py-16">
                <div class="flex flex-wrap items-end justify-between gap-4">
                    <h2 class="font-display text-4xl tracking-tight text-ink dark:text-paper sm:text-5xl">Selected writing</h2>
                    <NuxtLink to="/blog" class="text-sm font-medium text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint">All posts</NuxtLink>
                </div>

                <div class="mt-8">
                    <article v-for="post in posts" :key="post.path" class="relative border-t border-rule py-7 dark:border-night-rule">
                        <div class="grid gap-3 sm:grid-cols-[9rem_minmax(0,1fr)] sm:gap-8">
                            <div>
                                <p class="font-mono text-xs text-moss dark:text-night-moss">{{ formatPostDate(post.publishedAt) }}</p>
                                <p class="mt-1 font-mono text-[11px] text-pine dark:text-mint">{{ post.category }}</p>
                            </div>
                            <div>
                                <h3 class="max-w-2xl font-display text-2xl leading-snug tracking-tight text-ink dark:text-paper sm:text-3xl">
                                    <NuxtLink :to="post.path" class="transition-colors after:absolute after:inset-0 hover:text-pine dark:hover:text-mint">{{ post.title }}</NuxtLink>
                                </h3>
                                <p class="mt-2 max-w-2xl text-sm leading-6 text-moss dark:text-night-moss">{{ post.description }}</p>
                            </div>
                        </div>
                    </article>

                    <p v-if="!posts?.length" class="border-t border-rule py-8 text-sm text-moss dark:border-night-rule dark:text-night-moss">Posts are on the way.</p>
                </div>
            </div>
        </section>

        <section class="mx-auto max-w-6xl px-5 py-14 sm:px-8 sm:py-16">
            <h2 class="font-display text-4xl tracking-tight text-ink dark:text-paper sm:text-5xl">What I work on</h2>
            <div class="mt-8 grid gap-8 sm:grid-cols-3 sm:gap-10">
                <div v-for="item in focus" :key="item.title" class="border-t border-rule pt-4 dark:border-night-rule">
                    <h3 class="text-base font-semibold text-ink dark:text-paper">{{ item.title }}</h3>
                    <p class="mt-2 text-sm leading-6 text-moss dark:text-night-moss">{{ item.description }}</p>
                </div>
            </div>
        </section>

        <section class="border-t border-rule dark:border-night-rule">
            <div class="mx-auto max-w-6xl px-5 py-14 sm:px-8 sm:py-16">
                <div class="flex flex-wrap items-end justify-between gap-4">
                    <h2 class="font-display text-4xl tracking-tight text-ink dark:text-paper sm:text-5xl">Experience</h2>
                    <NuxtLink to="/experience" class="text-sm font-medium text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint">Full experience</NuxtLink>
                </div>
                <div class="mt-8">
                    <article v-for="item in experiencePreview" :key="`${item.company}-${item.period}`" class="border-t border-rule py-6 dark:border-night-rule">
                        <div class="grid gap-2 sm:grid-cols-[9rem_minmax(0,1fr)] sm:gap-8">
                            <p class="font-mono text-xs text-moss dark:text-night-moss">{{ item.period }}</p>
                            <div>
                                <p class="font-medium text-ink dark:text-paper">{{ item.role }}</p>
                                <p class="mt-1 text-sm text-moss dark:text-night-moss">{{ item.company }}<span v-if="item.context">, {{ item.context }}</span></p>
                            </div>
                        </div>
                    </article>
                </div>
            </div>
        </section>

        <section class="border-t border-rule dark:border-night-rule">
            <div class="mx-auto flex max-w-6xl flex-col gap-6 px-5 py-14 sm:px-8 sm:py-16 md:flex-row md:items-end md:justify-between">
                <div>
                    <h2 class="max-w-2xl text-balance font-display text-4xl tracking-tight text-ink dark:text-paper sm:text-5xl">Have a hard problem worth building?</h2>
                    <p class="mt-3 max-w-xl text-base leading-7 text-moss dark:text-night-moss">I'm open to full-time roles, consulting, and conversations about production AI.</p>
                </div>
                <a href="mailto:denys.menfredy7@gmail.com" class="font-display text-2xl text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint sm:text-3xl">denys.menfredy7@gmail.com</a>
            </div>
        </section>
    </div>
</template>

<script setup lang="ts">
import { formatPostDate } from '~/utils/postDate'
import { career } from '~/utils/profile'

const { data: posts } = await useAsyncData('home-writing', () =>
    queryCollection('blog').order('publishedAt', 'DESC').limit(3).all())

const experiencePreview = career.slice(0, 3).map(company => ({
    company: company.name,
    role: company.roles[0]?.title ?? '',
    period: company.roles[0]?.period ?? '',
    context: company.context,
}))

const focus = [
    {
        title: 'Applied AI',
        description: 'Retrieval, evaluation, streaming, and agentic workflows that hold up outside a demo.',
    },
    {
        title: 'Full-stack systems',
        description: 'Python, TypeScript, React, FastAPI, and the data model that ties them together.',
    },
    {
        title: 'Reliability',
        description: 'Clear boundaries, observable failures, and tests that make AI features safer to change.',
    },
]

useSeoMeta({
    title: 'Denys Menfredy',
    description: 'Full-stack engineer building reliable AI systems, backend services, and modern web applications.',
    ogTitle: 'Denys Menfredy',
    ogDescription: 'Full-stack engineer building reliable AI systems, backend services, and modern web applications.',
    ogType: 'website',
})
</script>
