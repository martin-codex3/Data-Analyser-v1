<script lang="ts">
  import "./layout.css";
  import favicon from "#lib/assets/favicon.svg";
  import type { LayoutProps } from "./$types";
  import { Toaster } from "svelte-sonner";

  let { children }: LayoutProps = $props();
</script>

<svelte:head>
  <link rel="icon" href={favicon} />
</svelte:head>

<main class="h-screen bg-primary-main-gray">
  <Toaster richColors position="top-right" />
  <section>
    {@render children()}
  </section>
</main>
