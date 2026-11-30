# Writing blog posts

Add a Markdown file under `content/blog/`. Its location determines its URL: `content/blog/my-post.md` becomes `/blog/my-post`, and `content/blog/code/my-post.md` becomes `/blog/code/my-post`. Keep the file path stable after sharing a post.

Start each file with frontmatter:

```yaml
---
title: 'What I learned building a small search feature'
description: 'The indexing approach I tried, the tradeoffs I found, and what I would change next.'
category: 'Engineering'
publishedAt: '2026-10-06T09:00:00-03:00'
tags: ['search', 'full-stack']
---
```

| Field | Required | Purpose |
| --- | --- | --- |
| `title` | Yes | Post title, shown on the page and in previews. |
| `description` | Yes | One or two sentences about what the reader will learn; 10–300 characters. |
| `category` | Yes | One of `Engineering`, `AI / Machine Learning`, `Architecture`, `Tutorials`, `Personal`, or `Career`. Used for the blog index filters and article metadata. |
| `publishedAt` | Yes | Original publication time in ISO 8601 format with a timezone. The blog sorts by this value and displays dates in UTC. |
| `updatedAt` | No | Time of a substantive revision, in the same format. Do not change `publishedAt` when updating a post. |
| `tags` | No | A short list of topics; defaults to an empty list. |
| `image` | No | Cover image path under `public/`, for example `/images/blog/my-post/cover.webp`. Shown above the article and used in social previews. |
| `imageAlt` | No | A concise description of the cover image for screen readers; falls back to the post title. |

The page template renders the post title as its `h1`, so begin the Markdown body with a paragraph or an `##` heading. Check that dates and descriptions are accurate before publishing.

## Code blocks

Specify the language after the opening fence to enable syntax highlighting:

````markdown
```python
message = "Hello, World!"
print(message)
```
````

The blog uses Shiki with GitHub light and dark themes that follow the site's color-mode toggle. Bundled languages include `typescript`, `javascript`, `python`, `sql`, `bash`, `json`, `html`, `css`, and `vue`. Add other languages to `content.build.markdown.highlight.langs` in `nuxt.config.ts` before using them. Unlabeled fences and `text` blocks remain plain text.
