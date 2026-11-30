<template>
    <div class="mx-auto max-w-6xl px-5 pb-20 pt-14 sm:px-8 sm:pt-20 lg:pt-24">
        <div class="grid gap-12 lg:grid-cols-[1.1fr_0.9fr] lg:gap-20">
            <div>
                <h1 class="max-w-3xl font-display text-[clamp(3.25rem,6.5vw,5.2rem)] leading-[0.92] tracking-[-0.045em] text-ink dark:text-paper">Let's talk.</h1>
                <p class="mt-7 max-w-xl text-lg leading-8 text-moss dark:text-night-moss">
                    I'm always open to discussing new projects, technical ideas, or roles where I can build reliable AI and full-stack products.
                </p>
                <p class="mt-4 max-w-xl text-base leading-7 text-moss dark:text-night-moss">
                    The fastest way to reach me is email. I read everything and reply when I can.
                </p>
                <a href="mailto:denys.menfredy7@gmail.com" class="mt-8 inline-block font-display text-2xl tracking-tight text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint sm:text-3xl">denys.menfredy7@gmail.com</a>
                <div class="mt-10 max-w-md border-t border-rule pt-5 dark:border-night-rule">
                    <p class="text-sm font-medium text-ink dark:text-paper">Currently</p>
                    <p class="mt-2 text-sm leading-6 text-moss dark:text-night-moss">Building Vautrin OS and writing about production AI.</p>
                </div>
            </div>

            <div class="border-t border-rule pt-8 dark:border-night-rule lg:border-t-0 lg:pt-0">
                <h2 class="text-sm font-medium text-ink dark:text-paper">Elsewhere</h2>
                <ul class="mt-4 divide-y divide-rule border-y border-rule dark:divide-night-rule dark:border-night-rule">
                    <li v-for="link in links" :key="link.label">
                        <a
                            :href="link.href"
                            :target="link.external ? '_blank' : undefined"
                            :rel="link.external ? 'noopener noreferrer' : undefined"
                            :download="link.download"
                            class="flex items-baseline justify-between gap-4 py-4 text-base text-ink transition-colors hover:text-pine dark:text-paper dark:hover:text-mint"
                        >
                            <span>{{ link.label }}</span>
                            <span class="text-sm text-moss dark:text-night-moss">{{ link.note }}</span>
                        </a>
                    </li>
                </ul>

                <div class="mt-10">
                    <h2 class="text-sm font-medium text-ink dark:text-paper">What I'm open to</h2>
                    <ul class="mt-4 space-y-2 text-sm leading-6 text-moss dark:text-night-moss">
                        <li>Full-time software engineering roles</li>
                        <li>Consulting on production AI and full-stack systems</li>
                        <li>Technical conversations and writing feedback</li>
                    </ul>
                </div>

                <p class="mt-10 text-sm leading-6 text-moss dark:text-night-moss">
                    Prefer to read first?
                    <NuxtLink to="/blog" class="text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint">Browse the blog</NuxtLink>.
                </p>
            </div>
        </div>
    </div>
</template>

<script setup lang="ts">
const links = [
    { label: 'GitHub', href: 'https://github.com/DenysMenfredy', note: '@DenysMenfredy', external: true },
    { label: 'LinkedIn', href: 'https://linkedin.com/in/denysmenfredy', note: 'in/denysmenfredy', external: true },
    { label: 'Résumé', href: '/files/resume_2026_FS_Nov.pdf', note: 'PDF', external: false, download: 'resume_2026_FS_Nov.pdf' },
]

useSeoMeta({
    title: 'Contact',
    description: 'Get in touch with Denys Menfredy about software engineering roles, consulting, or technical conversations.',
    ogTitle: 'Contact Denys Menfredy',
    ogDescription: 'Get in touch about software engineering roles, consulting, or technical conversations.',
})
</script>
