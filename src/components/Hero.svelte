<script>
    export let headline = "insert headline";
    export let body = "";
    export let imageSrc = "";
    export let image = "";
    export let level = 1;
</script>
<div class="relative isolate overflow-hidden bg-slate-900 px-6 lg:px-8 mb-12">
  <div class="absolute inset-0 -z-10">
    {#if imageSrc || image}
      <img
        class="h-full w-full object-cover"
        src={imageSrc || image}
        alt=""
      />
    {:else}
    <div class="h-full w-full bg-gradient-to-r from-slate-900 to-teal-900">
    </div>
    {/if}
    <div class="absolute inset-0 bg-slate-950/65"></div>
  </div>

  <div class="relative mx-auto max-w-3xl py-24 sm:py-32 lg:py-40">
    <div class="text-center">
      {#if level === 1}
        <h1 class="text-4xl font-bold tracking-tight text-white sm:text-6xl">{headline}</h1>
      {:else}
        <h2 class="text-4xl font-bold tracking-tight text-white sm:text-5xl">{headline}</h2>
      {/if}
      {#if body}<p class="mt-5 text-lg leading-8 text-white sm:text-xl">{body}</p>{/if}
    </div>
  </div>
</div>
