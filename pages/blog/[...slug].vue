<template>
    <div v-if="page" class="mx-auto max-w-3xl px-5 pb-20 pt-12 sm:px-8 sm:pt-16">
        <NuxtLink to="/blog" class="text-sm font-medium text-moss underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-night-moss dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">All posts</NuxtLink>

        <header class="mt-10">
            <p class="font-mono text-xs font-medium text-pine dark:text-mint">{{ page.category }}</p>
            <h1 class="mt-3 text-balance font-display text-[clamp(2.7rem,6vw,4.8rem)] leading-[0.98] tracking-[-0.04em] text-ink dark:text-paper">{{ page.title }}</h1>
            <p class="mt-6 max-w-2xl text-lg leading-8 text-moss dark:text-night-moss">{{ page.description }}</p>
            <p class="mt-5 text-sm text-moss dark:text-night-moss">By <span class="font-medium text-ink dark:text-paper">Denys Menfredy</span>, software engineer</p>

            <dl class="mt-8 grid grid-cols-2 gap-x-8 gap-y-5 border-t border-rule pt-6 text-sm dark:border-night-rule sm:grid-cols-3">
                <div>
                    <dt class="text-moss dark:text-night-moss">Published</dt>
                    <dd class="mt-1 font-mono text-xs font-medium text-ink dark:text-paper">
                        <time :datetime="String(page.publishedAt)">{{ formatPostDate(page.publishedAt) }}</time>
                    </dd>
                </div>
                <div>
                    <dt class="text-moss dark:text-night-moss">Reading time</dt>
                    <dd class="mt-1 font-mono text-xs font-medium text-ink dark:text-paper">{{ readingTime.formattedTime }}</dd>
                </div>
                <div v-if="page.tags.length" class="col-span-2 sm:col-span-1">
                    <dt class="text-moss dark:text-night-moss">Topics</dt>
                    <dd class="mt-1 font-mono text-xs leading-5 text-ink dark:text-paper">{{ page.tags.join(', ') }}</dd>
                </div>
            </dl>

            <p v-if="page.updatedAt" class="mt-4 font-mono text-xs text-moss dark:text-night-moss">
                Updated <time :datetime="String(page.updatedAt)">{{ formatPostDate(page.updatedAt) }}</time>
            </p>
        </header>

        <figure v-if="page.image" class="mt-10 border border-rule dark:border-night-rule">
            <NuxtImg :src="page.image" :alt="page.imageAlt || page.title" width="1600" height="900" class="aspect-[16/9] w-full object-cover" />
        </figure>

        <nav v-if="tocLinks.length" class="mt-10 border-y border-rule py-5 dark:border-night-rule" aria-label="Table of contents">
            <p class="text-sm font-medium text-ink dark:text-paper">Contents</p>
            <ol class="mt-3 grid gap-x-8 gap-y-1 sm:grid-cols-2">
                <li v-for="link in tocLinks" :key="link.id">
                    <a :href="`#${link.id}`" class="text-sm leading-6 text-moss underline decoration-transparent underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-night-moss dark:hover:text-mint dark:hover:decoration-mint">{{ link.text }}</a>
                </li>
            </ol>
        </nav>

        <div class="prose prose-lg mt-10 max-w-article prose-headings:scroll-mt-28 prose-pre:overflow-x-auto prose-pre:font-mono prose-code:font-mono prose-img:border prose-img:border-rule dark:prose-invert dark:prose-img:border-night-rule">
            <ContentRenderer :value="page" />
        </div>

        <section class="mt-14 border-t border-rule pt-8 dark:border-night-rule" aria-label="About the author">
            <div class="flex flex-col gap-6 sm:flex-row sm:items-start sm:justify-between">
                <div class="flex items-start gap-4">
                    <NuxtImg src="/img/me.jpeg" alt="Denys Menfredy" width="96" height="96" class="h-14 w-14 rounded-full object-cover" />
                    <div>
                        <p class="font-medium text-ink dark:text-paper">Denys Menfredy</p>
                        <p class="mt-1 max-w-md text-sm leading-6 text-moss dark:text-night-moss">
                            Full-stack engineer building reliable AI systems. I write about the decisions behind them.
                        </p>
                    </div>
                </div>
                <div class="flex flex-wrap items-center gap-4 text-sm">
                    <button type="button" class="font-medium text-ink underline decoration-rule underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint" @click="copyPostLink">Copy link</button>
                    <NuxtLink to="/about" class="font-medium text-ink underline decoration-rule underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">About me</NuxtLink>
                </div>
            </div>
            <p v-if="shareStatus" class="mt-3 text-sm text-moss dark:text-night-moss" role="status">{{ shareStatus }}</p>
        </section>

        <nav v-if="previousPost || nextPost" class="mt-14 grid gap-8 border-t border-rule pt-8 dark:border-night-rule sm:grid-cols-2" aria-label="Post navigation">
            <NuxtLink v-if="previousPost" :to="previousPost.path" class="group">
                <span class="font-mono text-xs text-moss dark:text-night-moss">Previous</span>
                <span class="mt-2 block text-balance font-display text-2xl leading-snug tracking-tight text-ink transition-colors group-hover:text-pine dark:text-paper dark:group-hover:text-mint">{{ previousPost.title }}</span>
            </NuxtLink>
            <NuxtLink v-if="nextPost" :to="nextPost.path" class="group sm:text-right">
                <span class="font-mono text-xs text-moss dark:text-night-moss">Next</span>
                <span class="mt-2 block text-balance font-display text-2xl leading-snug tracking-tight text-ink transition-colors group-hover:text-pine dark:text-paper dark:group-hover:text-mint">{{ nextPost.title }}</span>
            </NuxtLink>
        </nav>

        <section v-if="relatedPosts?.length" class="mt-14 border-t border-rule pt-8 dark:border-night-rule">
            <div class="flex flex-wrap items-end justify-between gap-4">
                <h2 class="font-display text-3xl tracking-tight text-ink dark:text-paper">More posts</h2>
                <NuxtLink to="/blog" class="text-sm font-medium text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint">All posts</NuxtLink>
            </div>
            <div class="mt-4">
                <article v-for="post in relatedPosts" :key="post.path" class="relative border-t border-rule py-5 first:border-t-0 first:pt-0 dark:border-night-rule">
                    <div class="grid gap-2 sm:grid-cols-[8rem_minmax(0,1fr)] sm:gap-6">
                        <p class="font-mono text-xs text-moss dark:text-night-moss">{{ formatPostDate(post.publishedAt) }}</p>
                        <h3 class="text-balance font-display text-2xl leading-snug tracking-tight text-ink dark:text-paper">
                            <NuxtLink :to="post.path" class="transition-colors after:absolute after:inset-0 hover:text-pine dark:hover:text-mint">{{ post.title }}</NuxtLink>
                        </h3>
                    </div>
                </article>
            </div>
        </section>
    </div>

    <section v-else class="mx-auto flex min-h-[65vh] max-w-3xl flex-col items-start justify-center px-5 py-16 sm:px-8">
        <p class="text-sm font-medium text-pine dark:text-mint">404</p>
        <h1 class="mt-3 font-display text-5xl tracking-tight text-ink dark:text-paper sm:text-6xl">Post not found</h1>
        <p class="mt-4 max-w-lg text-lg leading-8 text-moss dark:text-night-moss">This post does not exist or may have moved.</p>
        <NuxtLink to="/blog" class="mt-8 text-sm font-medium text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint">Browse all posts</NuxtLink>
    </section>
</template>

<script setup lang="ts">
import { calculateReadingTime, extractTextContent } from '~/utils/readingTime'
import { formatPostDate } from '~/utils/postDate'
import { absoluteUrl, canonicalUrl } from '~/utils/site'

interface TocEntry {
    id: string
    text: string
    depth: number
    children?: TocEntry[]
}

definePageMeta({ layout: 'blog' })

const route = useRoute()
const postPath = route.path.replace(/\/+$/, '') || '/'
const { data: page } = await useAsyncData('blog-post:' + postPath, () =>
    queryCollection('blog').path(postPath).first())

const { data: relatedPosts } = await useAsyncData('blog-related:' + postPath, () =>
    queryCollection('blog')
        .where('path', '<>', postPath)
        .order('publishedAt', 'DESC')
        .limit(3)
        .all())

const { data: allPosts } = await useAsyncData('blog-all:' + postPath, () =>
    queryCollection('blog').order('publishedAt', 'DESC').all())

const postIndex = computed(() => (allPosts.value ?? []).findIndex(post => post.path === postPath))
const previousPost = computed(() => postIndex.value >= 0 ? (allPosts.value?.[postIndex.value + 1] ?? null) : null)
const nextPost = computed(() => postIndex.value > 0 ? (allPosts.value?.[postIndex.value - 1] ?? null) : null)

const readingTime = computed(() => {
    if (!page.value?.body) return { formattedTime: '1 min read' }
    return calculateReadingTime(extractTextContent(page.value.body))
})

const flattenToc = (links: TocEntry[]): TocEntry[] =>
    links.flatMap(link => [link, ...(link.children ? flattenToc(link.children) : [])])

const tocLinks = computed(() =>
    flattenToc((page.value?.body?.toc?.links ?? []) as TocEntry[]).filter(link => link.depth === 2)
)

const shareStatus = ref('')
async function copyPostLink() {
    try {
        await navigator.clipboard.writeText(window.location.href)
        shareStatus.value = 'Link copied'
    } catch {
        shareStatus.value = 'Could not copy the link'
    }
}

useSeoMeta({
    title: () => page.value?.title ?? 'Post not found',
    description: () => page.value?.description,
    ogTitle: () => page.value?.title,
    ogDescription: () => page.value?.description,
    ogType: 'article',
    ogImage: () => page.value?.image ? absoluteUrl(page.value.image) : undefined,
    ogImageAlt: () => page.value?.imageAlt || page.value?.title,
    articlePublishedTime: () => page.value?.publishedAt ? String(page.value.publishedAt) : undefined,
    articleModifiedTime: () => page.value?.updatedAt ? String(page.value.updatedAt) : undefined,
    twitterCard: () => page.value?.image ? 'summary_large_image' : 'summary',
    twitterImage: () => page.value?.image ? absoluteUrl(page.value.image) : undefined,
    twitterImageAlt: () => page.value?.imageAlt || page.value?.title,
})

useHead({
    meta: [{ name: 'author', content: 'Denys Menfredy' }],
    script: [{
        type: 'application/ld+json',
        innerHTML: () => {
            if (!page.value) return ''
            const url = canonicalUrl(postPath)
            const publishedAt = page.value.publishedAt ? new Date(page.value.publishedAt).toISOString() : undefined
            const updatedAt = page.value.updatedAt ? new Date(page.value.updatedAt).toISOString() : publishedAt
            return JSON.stringify({
                '@context': 'https://schema.org',
                '@type': 'BlogPosting',
                headline: page.value.title,
                description: page.value.description,
                datePublished: publishedAt,
                dateModified: updatedAt,
                author: {
                    '@type': 'Person',
                    name: 'Denys Menfredy',
                    url: canonicalUrl('/about'),
                },
                image: page.value.image ? absoluteUrl(page.value.image) : undefined,
                url,
                mainEntityOfPage: {
                    '@type': 'WebPage',
                    '@id': url,
                },
                articleSection: page.value.category,
                keywords: page.value.tags.join(', '),
                inLanguage: 'en',
            })
        },
    }],
})
</script>
