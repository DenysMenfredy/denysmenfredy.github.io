<template>
    <footer class="mt-20 border-t border-rule bg-paper px-5 py-12 dark:border-night-rule dark:bg-night sm:px-8">
        <div class="mx-auto grid max-w-6xl gap-10 md:grid-cols-[1.4fr_1fr_1fr]">
            <div>
                <NuxtLink to="/" class="font-display text-2xl tracking-tight text-ink hover:text-pine dark:text-paper dark:hover:text-mint">Denys Menfredy</NuxtLink>
                <p class="mt-3 max-w-sm text-sm leading-6 text-moss dark:text-night-moss">
                    Software engineer building reliable AI systems and full-stack products.
                </p>
            </div>

            <nav aria-label="Footer pages">
                <h2 class="text-sm font-medium text-ink dark:text-paper">Pages</h2>
                <ul class="mt-4 space-y-2 text-sm text-moss dark:text-night-moss">
                    <li><NuxtLink to="/" class="transition-colors hover:text-pine dark:hover:text-mint">Home</NuxtLink></li>
                    <li><NuxtLink to="/blog" class="transition-colors hover:text-pine dark:hover:text-mint">Blog</NuxtLink></li>
                    <li><NuxtLink to="/experience" class="transition-colors hover:text-pine dark:hover:text-mint">Experience</NuxtLink></li>
                    <li><NuxtLink to="/about" class="transition-colors hover:text-pine dark:hover:text-mint">About</NuxtLink></li>
                    <li><NuxtLink to="/contact" class="transition-colors hover:text-pine dark:hover:text-mint">Contact</NuxtLink></li>
                </ul>
            </nav>

            <div>
                <h2 class="text-sm font-medium text-ink dark:text-paper">Elsewhere</h2>
                <ul class="mt-4 space-y-2 text-sm text-moss dark:text-night-moss">
                    <li><a href="https://github.com/DenysMenfredy" target="_blank" rel="noopener noreferrer" class="transition-colors hover:text-pine dark:hover:text-mint">GitHub</a></li>
                    <li><a href="https://linkedin.com/in/denysmenfredy" target="_blank" rel="noopener noreferrer" class="transition-colors hover:text-pine dark:hover:text-mint">LinkedIn</a></li>
                    <li><a href="mailto:denys.menfredy7@gmail.com" class="transition-colors hover:text-pine dark:hover:text-mint">Email</a></li>
                    <li><a href="/files/resume_2024_mle.pdf" target="_blank" download="resume_2024_mle.pdf" class="transition-colors hover:text-pine dark:hover:text-mint">Résumé</a></li>
                </ul>
            </div>
        </div>

        <div class="mx-auto mt-12 flex max-w-6xl flex-col gap-2 border-t border-rule pt-6 text-xs text-moss dark:border-night-rule dark:text-night-moss sm:flex-row sm:items-center sm:justify-between">
            <p>&copy; {{ currentYear }} Denys Menfredy</p>
            <p>Built with Nuxt</p>
        </div>
    </footer>
</template>

<script setup lang="ts">
const currentYear = new Date().getFullYear()
</script>
