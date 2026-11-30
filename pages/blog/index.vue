<template>
    <section class="mx-auto max-w-6xl px-5 pb-20 pt-14 sm:px-8 sm:pt-20">
        <header class="max-w-3xl">
            <h1 class="text-balance font-display text-[clamp(3.25rem,6vw,5rem)] leading-[0.95] tracking-[-0.045em] text-ink dark:text-paper">Notes from the work.</h1>
            <p class="mt-5 max-w-2xl text-lg leading-8 text-moss dark:text-night-moss">
                Essays on production AI, full-stack systems, and the engineering decisions behind them.
            </p>
        </header>

        <div class="mt-10 border-y border-rule py-4 dark:border-night-rule">
            <div class="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
                <div class="flex flex-wrap items-center gap-x-5 gap-y-2" role="group" aria-label="Filter posts by category">
                    <button
                        v-for="category in categories"
                        :key="category"
                        type="button"
                        :aria-pressed="activeCategory === category"
                        class="border-b-2 pb-1 text-sm font-medium transition-colors"
                        :class="activeCategory === category
                            ? 'border-pine text-pine dark:border-mint dark:text-mint'
                            : 'border-transparent text-moss hover:text-ink dark:text-night-moss dark:hover:text-paper'"
                        @click="activeCategory = category"
                    >
                        {{ category }}
                    </button>
                </div>

                <div class="flex flex-col gap-3 sm:flex-row sm:items-center">
                    <label for="tag-filter" class="sr-only">Filter by topic</label>
                    <select
                        id="tag-filter"
                        v-model="activeTag"
                        class="border border-rule bg-transparent px-3 py-2 text-sm text-ink focus:border-pine focus:outline-none dark:border-night-rule dark:text-paper dark:focus:border-mint"
                    >
                        <option value="">All topics</option>
                        <option v-for="tag in allTags" :key="tag" :value="tag">{{ tag }}</option>
                    </select>

                    <div>
                        <label for="post-search" class="sr-only">Search posts</label>
                        <input
                            id="post-search"
                            v-model="searchQuery"
                            type="search"
                            placeholder="Search posts"
                            class="w-full border border-rule bg-transparent px-3 py-2 text-sm text-ink placeholder:text-moss focus:border-pine focus:outline-none dark:border-night-rule dark:text-paper dark:placeholder:text-night-moss dark:focus:border-mint sm:w-56"
                        />
                    </div>
                </div>
            </div>

            <div class="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1 font-mono text-xs text-moss dark:text-night-moss">
                <span aria-live="polite">{{ filteredPosts.length }} {{ filteredPosts.length === 1 ? 'post' : 'posts' }}</span>
                <button v-if="hasFilters" type="button" class="text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint" @click="resetFilters">Clear filters</button>
            </div>
        </div>

        <article v-if="leadPost" class="mt-10 border-t border-rule pt-8 dark:border-night-rule">
            <div class="grid gap-8 lg:grid-cols-[1.05fr_0.95fr] lg:items-end">
                <NuxtLink v-if="leadPost.image" :to="leadPost.path" class="block border border-rule dark:border-night-rule">
                    <NuxtImg
                        :src="leadPost.image"
                        :alt="leadPost.imageAlt || leadPost.title"
                        width="1600"
                        height="900"
                        class="aspect-[16/9] w-full object-cover"
                    />
                </NuxtLink>

                <div :class="leadPost.image ? 'lg:pb-2' : 'lg:col-span-2'">
                    <p class="font-mono text-xs font-medium text-pine dark:text-mint">{{ leadPost.category }}</p>
                    <div class="mt-2 flex flex-wrap items-center gap-x-4 gap-y-1 font-mono text-xs text-moss dark:text-night-moss">
                        <time :datetime="String(leadPost.publishedAt)">{{ formatPostDate(leadPost.publishedAt) }}</time>
                        <span>{{ leadPost.readingTime }}</span>
                        <span v-if="leadPost.updatedAt">Updated {{ formatPostDate(leadPost.updatedAt) }}</span>
                    </div>
                    <h2 class="mt-3 max-w-2xl text-balance font-display text-4xl leading-[1.02] tracking-tight text-ink dark:text-paper sm:text-5xl">
                        <NuxtLink :to="leadPost.path" class="transition-colors hover:text-pine dark:hover:text-mint">{{ leadPost.title }}</NuxtLink>
                    </h2>
                    <p class="mt-4 max-w-xl text-base leading-7 text-moss dark:text-night-moss">{{ leadPost.description }}</p>
                    <p v-if="leadPost.tags.length" class="mt-5 font-mono text-xs text-moss dark:text-night-moss">{{ leadPost.tags.join(', ') }}</p>
                </div>
            </div>
        </article>

        <div v-if="remainingPosts.length" class="mt-4">
            <article v-for="post in remainingPosts" :key="post.path" class="group relative border-t border-rule py-8 dark:border-night-rule">
                <div class="grid gap-4 sm:gap-8" :class="post.image ? 'sm:grid-cols-[7rem_minmax(0,1fr)_9rem]' : 'sm:grid-cols-[7rem_minmax(0,1fr)]'">
                    <div class="font-mono text-xs text-moss dark:text-night-moss">
                        <p>{{ formatPostDate(post.publishedAt) }}</p>
                        <p class="mt-1 text-[11px]">{{ post.readingTime }}</p>
                    </div>
                    <div>
                        <p class="font-mono text-xs font-medium text-pine dark:text-mint">{{ post.category }}</p>
                        <h2 class="mt-2 max-w-2xl text-balance font-display text-2xl leading-snug tracking-tight text-ink dark:text-paper sm:text-[2rem]">
                            <NuxtLink :to="post.path" class="transition-colors after:absolute after:inset-0 group-hover:text-pine dark:group-hover:text-mint">{{ post.title }}</NuxtLink>
                        </h2>
                        <p class="mt-2 max-w-2xl text-sm leading-6 text-moss dark:text-night-moss">{{ post.description }}</p>
                        <p v-if="post.tags.length" class="mt-3 font-mono text-xs text-moss dark:text-night-moss">{{ post.tags.join(', ') }}</p>
                        <p v-if="post.updatedAt" class="mt-2 font-mono text-xs text-moss dark:text-night-moss">Updated {{ formatPostDate(post.updatedAt) }}</p>
                    </div>
                    <div v-if="post.image" class="hidden self-start border border-rule dark:border-night-rule sm:block">
                        <NuxtImg
                            :src="post.image"
                            :alt="post.imageAlt || post.title"
                            width="320"
                            height="180"
                            class="aspect-[16/9] w-full object-cover"
                        />
                    </div>
                </div>
            </article>
        </div>

        <div v-if="!postsWithMeta.length" class="mt-12 border-t border-rule py-8 text-sm text-moss dark:border-night-rule dark:text-night-moss">
            Posts are on the way.
        </div>
        <div v-else-if="!filteredPosts.length" class="mt-12 border-t border-rule py-8 text-sm text-moss dark:border-night-rule dark:text-night-moss" role="status">
            No posts match these filters.
            <button type="button" class="ml-2 text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint" @click="resetFilters">Clear filters</button>
        </div>
    </section>
</template>

<script setup lang="ts">
import { formatPostDate } from '~/utils/postDate'
import { calculateReadingTime, extractTextContent } from '~/utils/readingTime'

definePageMeta({ layout: 'blog' })

const { data: posts } = await useAsyncData('blog', () =>
    queryCollection('blog').order('publishedAt', 'DESC').all())

const postsWithMeta = computed(() =>
    (posts.value ?? []).map(post => ({
        ...post,
        readingTime: post.body
            ? calculateReadingTime(extractTextContent(post.body)).formattedTime
            : '1 min read',
    }))
)

const activeCategory = ref('All')
const activeTag = ref('')
const searchQuery = ref('')

const categoryOrder = [
    'AI / Machine Learning',
    'Architecture',
    'Engineering',
    'Tutorials',
    'Personal',
    'Career',
]

const categories = computed(() => {
    const present = Array.from(new Set(postsWithMeta.value.map(post => post.category)))
    const ordered = categoryOrder.filter(category => present.includes(category))
    const extras = present.filter(category => !categoryOrder.includes(category)).sort()
    return ['All', ...ordered, ...extras]
})

const allTags = computed(() =>
    Array.from(new Set(postsWithMeta.value.flatMap(post => post.tags))).sort((a, b) => a.localeCompare(b))
)

const hasFilters = computed(() =>
    activeCategory.value !== 'All' || activeTag.value !== '' || searchQuery.value.trim() !== ''
)

const filteredPosts = computed(() => {
    const query = searchQuery.value.trim().toLowerCase()

    return postsWithMeta.value.filter(post => {
        if (activeCategory.value !== 'All' && post.category !== activeCategory.value) return false
        if (activeTag.value && !post.tags.includes(activeTag.value)) return false
        if (!query) return true
        return [post.title, post.description, post.category, ...post.tags]
            .join(' ')
            .toLowerCase()
            .includes(query)
    })
})

const leadPost = computed(() => filteredPosts.value[0])
const remainingPosts = computed(() => filteredPosts.value.slice(1))

const resetFilters = () => {
    activeCategory.value = 'All'
    activeTag.value = ''
    searchQuery.value = ''
}

useSeoMeta({
    title: 'Blog',
    description: 'Essays on production AI, full-stack systems, and the engineering decisions behind them.',
    ogTitle: 'Blog | Denys Menfredy',
    ogDescription: 'Essays on production AI, full-stack systems, and the engineering decisions behind them.',
    ogType: 'website',
})
</script>
