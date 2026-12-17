# Almost Home Wyoming Ghost Theme

This is a Ghost CMS version of the Almost Home Wyoming web app.

## Features
- Ported from Astro/Svelte to Handlebars.
- Uses Tailwind CSS v4 for styling.
- Fully manageable content via Ghost CMS.

## Setup
1. Upload this theme directory to your Ghost installation's `content/themes/` folder.
2. In the `ghost-theme` directory, run:
   ```bash
   npm install
   npm run build
   ```
3. Activate the theme in the Ghost admin panel.

## Key Templates
- `index.hbs`: Homepage with custom layout.
- `post.hbs`: Blog post template.
- `page.hbs`: Static page template.
- `page-stories.hbs`: Custom template for the "Stories" list page.
- `page-contact.hbs`: Custom template for the "Contact" page.

## Navigation
Configure your primary navigation in Ghost Admin to include:
- Home: `/`
- About: `/about/`
- Contact: `/contact/`
- Stories: `/stories/` (Create a page with slug `stories` and assign the `page-stories.hbs` template)
