<template>
    <div class="flex flex-1 flex-col">
        <section aria-labelledby="hero-name" class="mx-auto flex w-full max-w-6xl flex-1 flex-col justify-center px-5 py-12 sm:px-8 sm:py-16">
            <h1 id="hero-name" aria-label="Denys Menfredy" class="hero-name font-display text-[clamp(3.5rem,16.5vw,12rem)] font-semibold uppercase leading-[0.85] tracking-[-0.035em] text-ink dark:text-paper">
                <span class="block overflow-hidden pb-[0.04em]" aria-hidden="true">
                    <span class="hero-line block" style="--hero-delay: 100ms">Denys</span>
                </span>
                <span class="block overflow-hidden pb-[0.04em]" aria-hidden="true">
                    <span class="hero-line hero-outline block" style="--hero-delay: 200ms">Menfredy</span>
                </span>
            </h1>

            <div class="hero-reveal mt-10 grid grid-cols-2 gap-3 sm:flex sm:flex-wrap sm:items-center" style="--hero-delay: 420ms">
                <a
                    href="https://linkedin.com/in/denysmenfredy"
                    target="_blank"
                    rel="noopener noreferrer"
                    class="inline-flex items-center justify-center border border-rule px-4 py-3 text-sm font-medium text-ink transition duration-200 ease-out hover:-translate-y-0.5 hover:border-pine hover:text-pine motion-reduce:transform-none dark:border-night-rule dark:text-paper dark:hover:border-mint dark:hover:text-mint"
                >
                    LinkedIn
                </a>
                <a
                    href="https://github.com/DenysMenfredy"
                    target="_blank"
                    rel="noopener noreferrer"
                    class="inline-flex items-center justify-center border border-rule px-4 py-3 text-sm font-medium text-ink transition duration-200 ease-out hover:-translate-y-0.5 hover:border-pine hover:text-pine motion-reduce:transform-none dark:border-night-rule dark:text-paper dark:hover:border-mint dark:hover:text-mint"
                >
                    GitHub
                </a>
                <a
                    href="/files/resume_2026_FS_Nov.pdf"
                    download="resume_2026_FS_Nov.pdf"
                    class="col-span-2 inline-flex items-center justify-center bg-pine px-5 py-3 text-sm font-medium text-paper transition duration-200 ease-out hover:-translate-y-0.5 hover:bg-pine-deep motion-reduce:transform-none dark:bg-mint dark:text-night dark:hover:bg-paper sm:col-auto"
                >
                    Download Résumé
                </a>
            </div>
        </section>
    </div>
</template>

<script setup lang="ts">
useSeoMeta({
    title: 'Denys Menfredy',
    description: 'Software engineer building reliable AI systems and full-stack products. Notes on production AI, architecture, and engineering.',
    ogTitle: 'Denys Menfredy — Software engineer',
    ogDescription: 'Software engineer building reliable AI systems and full-stack products. Notes on production AI, architecture, and engineering.',
    ogType: 'website',
})
</script>
