<template>
    <div id="top" class="flex min-h-screen flex-col bg-paper text-ink dark:bg-night dark:text-paper">
        <a
            href="#main"
            class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[60] focus:border focus:border-pine focus:bg-paper focus:px-4 focus:py-2 focus:text-sm focus:font-medium focus:text-pine dark:focus:border-mint dark:focus:bg-night dark:focus:text-mint"
        >
            Skip to content
        </a>
        <AppHeader />
        <main id="main" class="flex flex-1 flex-col">
            <slot />
        </main>
    </div>
</template>
