<script>
    export let link;
</script>
<a
    class={
      "group cursor-pointer rounded-lg mt-5 inline-flex min-h-11 items-center justify-center border border-slate-400 px-5 py-2 text-sm font-semibold bg-white text-slate-900 hover:bg-slate-100 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-purple-600"
    }
    href={link}
>
    <slot></slot>
</a>
