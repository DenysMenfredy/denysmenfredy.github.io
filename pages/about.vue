<template>
    <div>
        <section class="mx-auto max-w-6xl px-5 pb-16 pt-14 sm:px-8 sm:pt-20 lg:pb-24 lg:pt-24">
            <div class="grid gap-12 lg:grid-cols-[minmax(0,1.15fr)_minmax(18rem,0.85fr)] lg:items-end">
                <div>
                    <h1 class="max-w-3xl text-balance font-display text-[clamp(3rem,6vw,5rem)] leading-[0.94] tracking-[-0.045em] text-ink dark:text-paper">
                        I build production software and AI systems.
                    </h1>
                    <p class="mt-8 max-w-2xl text-lg leading-8 text-moss dark:text-night-moss">
                        Full-stack engineer with around five years of experience building web applications, backend services, and AI-powered products. I work primarily with Python and TypeScript, from requirements and architecture through deployment and iteration.
                    </p>
                    <div class="mt-9 flex flex-wrap items-center gap-x-6 gap-y-3 text-sm font-medium">
                        <a href="mailto:denys.menfredy7@gmail.com" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">Email</a>
                        <a href="https://github.com/DenysMenfredy" target="_blank" rel="noopener noreferrer" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">GitHub</a>
                        <a href="https://linkedin.com/in/denysmenfredy" target="_blank" rel="noopener noreferrer" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">LinkedIn</a>
                        <NuxtLink to="/experience" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">Experience</NuxtLink>
                        <NuxtLink to="/blog" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">Blog</NuxtLink>
                    </div>
                </div>

                <div class="lg:pb-2">
                    <div class="border border-rule bg-paper-deep p-2 dark:border-night-rule dark:bg-night-surface">
                        <NuxtImg src="/img/me.jpeg" alt="Denys Menfredy" width="720" height="900" class="aspect-[4/5] w-full object-cover object-center" />
                    </div>
                    <p class="mt-3 text-xs leading-5 text-moss dark:text-night-moss">Full-stack AI software engineer.</p>
                </div>
            </div>
        </section>

        <section id="about" class="border-t border-rule dark:border-night-rule">
            <div class="mx-auto grid max-w-6xl gap-8 px-5 py-14 sm:px-8 sm:py-16 md:grid-cols-[0.55fr_1.45fr] md:gap-16">
                <SectionHeading title="Engineering across the stack." />
                <div class="space-y-5 text-base leading-8 text-moss dark:text-night-moss">
                    <p>I'm Denys, a Full-Stack AI Software Engineer with around five years of experience building web applications, backend services, and AI-powered products. I work primarily with Python and TypeScript, taking features from requirements and architecture through implementation, deployment, and iteration.</p>
                    <p>At Globo, I worked on production software, including an on-demand camera streaming platform. Alongside development, I mentored junior engineers and interns, reviewed code, and helped lead technical deliveries. Those experiences shaped how I approach engineering: clear decisions, maintainable code, and attention to how a system behaves once people depend on it.</p>
                    <p>My current focus is applied AI: LLM integrations, retrieval-augmented generation, and agentic workflows built on solid software engineering foundations. I also build independent products such as Vautrin OS and use Claude Code and Codex with specifications and architecture decision records to guide implementation. On this blog, I share practical lessons about full-stack development, system design, and building reliable AI applications.</p>
                </div>
            </div>
        </section>

        <section id="writing" class="border-t border-rule dark:border-night-rule">
            <div class="mx-auto grid max-w-6xl gap-8 px-5 py-14 sm:px-8 sm:py-16 md:grid-cols-[0.55fr_1.45fr] md:gap-16">
                <SectionHeading title="Why I write." />
                <div class="space-y-5 text-base leading-8 text-moss dark:text-night-moss">
                    <p>I use this space to document what I learn while building software and exploring applied AI. The posts are practical notes on production AI, full-stack systems, and the engineering decisions behind them.</p>
                    <p>Writing makes the trade-offs explicit and leaves a useful record for the next time I face a similar problem.</p>
                    <NuxtLink to="/blog" class="inline-block text-sm font-medium text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint">Browse the blog</NuxtLink>
                </div>
            </div>
        </section>

        <section id="contact" class="bg-pine-deep text-paper">
            <div class="mx-auto flex max-w-6xl flex-col gap-6 px-5 py-14 sm:px-8 sm:py-16 md:flex-row md:items-end md:justify-between">
                <div>
                    <h2 class="max-w-2xl text-balance font-display text-4xl tracking-tight sm:text-5xl">Let's build reliable products.</h2>
                    <p class="mt-3 max-w-xl text-base leading-7 text-paper/70">Open to full-time roles, consulting, and technical conversations.</p>
                </div>
                <div class="flex flex-wrap gap-3 text-sm font-medium">
                    <a href="mailto:denys.menfredy7@gmail.com" class="border border-paper/30 px-5 py-3 text-paper transition-colors hover:bg-paper hover:text-pine-deep">Email</a>
                    <a href="https://linkedin.com/in/denysmenfredy" target="_blank" rel="noopener noreferrer" class="border border-paper/30 px-5 py-3 text-paper transition-colors hover:bg-paper hover:text-pine-deep">LinkedIn</a>
                    <a href="https://github.com/DenysMenfredy" target="_blank" rel="noopener noreferrer" class="border border-paper/30 px-5 py-3 text-paper transition-colors hover:bg-paper hover:text-pine-deep">GitHub</a>
                </div>
            </div>
        </section>
    </div>
</template>

<script setup lang="ts">
useSeoMeta({
    title: 'About',
    description: 'Full-Stack AI Software Engineer with around five years of experience building production web, backend, cloud, and AI systems using Python and TypeScript.',
    ogTitle: 'About Denys Menfredy',
    ogDescription: 'Software engineer focused on production AI, full-stack systems, LLMs, RAG, agents, backend architecture, and reliable software engineering.',
    twitterTitle: 'About Denys Menfredy',
    twitterDescription: 'Software engineer focused on production AI, full-stack systems, LLMs, RAG, agents, backend architecture, and reliable software engineering.',
})


</script>
