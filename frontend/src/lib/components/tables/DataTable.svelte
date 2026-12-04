<script lang="ts">
    import { fly, slide } from "svelte/transition";
    import IconArrowsUpDown from "@iconify-svelte/tabler/arrows-up-down";
    import IconSortAscending from "@iconify-svelte/tabler/sort-ascending";
    import IconSortDescending from "@iconify-svelte/tabler/sort-descending";
    import ReloadIcon from "@iconify-svelte/tabler/reload";
    import ChevronLeftIcon from "@iconify-svelte/tabler/chevron-left";
    import ChevronRightIcon from "@iconify-svelte/tabler/chevron-right";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";
    import { createTable, FlexRender } from "@tanstack/svelte-table";
    import { features } from "./table_features";

    const { columns } = $props();
    let pageSizes: number[] = $state([10, 20, 30, 40, 50]);

    // the table instance here
    const table = $derived(
        createTable({
            features,
            columns,
            get data() {
                return this.data;
            },
        }),
    );
</script>

<div class="h-screen overflow-hidden flex items-center justify-end">
    <!-- for the preview card here -->
    <div
        transition:fly={{ x: 50, duration: 100, y: 10 }}
        class={[
            "relative bg-primary-slight-black rounded-4xl h-[calc(100vh-2rem)]",
            toggleNavigation.toggle ? "w-full" : "w-full",
        ]}
    >
        <div class="h-full flex flex-col items-stretch justify-between">
            <!-- for the table header here -->
            <div class="flex items-center px-5 py-5 justify-between">
                <div class="hidden md:block">
                    <input
                        type="search"
                        value={table.atoms.globalFilter.get() ?? ""}
                        oninput={(e) =>
                            table.setGlobalFilter(
                                (e.target as HTMLInputElement).value,
                            )}
                        placeholder="Search all columns"
                        class="w-full border outline-none px-3 bg-transparent rounded-xl border-white ring-0"
                    />
                </div>

                <div class="flex items-center gap-3">
                    <button
                        aria-label="refresh data"
                        title="New File"
                        class="flex items-center justify-center gap-2 font-semibold text-sm p-2 rounded-lg bg-primary-main-orange text-black cursor-pointer transition duration-200"
                    >
                        <IconPlus height="1.5em" class="shrink-0" />
                        <span class="first-letter:capitalize">new file</span>
                    </button>

                    <button
                        aria-label="refresh data"
                        title="Refresh"
                        class="flex items-center justify-center p-2 rounded-full text-gray-300 bg-black hover:border-black/10 cursor-pointer transition duration-200"
                    >
                        <ReloadIcon height="1.5em" class="shrink-0" />
                    </button>
                </div>
            </div>

            <div class="h-full overflow-auto scrollbar-none">
                <table class="w-full table-auto border-collapse">
                    <thead>
                        {#each table.getHeaderGroups() as headerGroup (headerGroup.id)}
                            <tr class="">
                                {#each headerGroup.headers as header}
                                    <th
                                        onclick={header.column.getToggleSortingHandler()}
                                        class="text-start p-4 font-normal border-b border-b-white/10 cursor-pointer hover:bg-black/30"
                                    >
                                        <div class="flex items-center gap-2">
                                            {#if !header.isPlaceholder}
                                                <FlexRender {header} />
                                            {/if}

                                            {#if header.column.getIsSorted() === "asc"}
                                                <IconSortAscending
                                                    height="1.2em"
                                                    class="shrink-0"
                                                />
                                            {:else if header.column.getIsSorted() === "desc"}
                                                <IconSortDescending
                                                    height="1.2em"
                                                    class="shrink-0"
                                                />
                                            {:else if header.column.getCanSort()}
                                                <IconArrowsUpDown
                                                    height="1.2em"
                                                    class="shrink-0"
                                                />
                                            {/if}
                                        </div>
                                    </th>
                                {/each}
                            </tr>
                        {/each}
                    </thead>

                    <tbody class="max-w-full">
                        {#each table.getRowModel().rows as rows (rows.id)}
                            <tr
                                class="relative odd:bg-black/10 text-start border-b border-b-white/10"
                            >
                                {#each rows.getAllCells() as cell (cell.id)}
                                    <td class="font-normal p-4 py-5">
                                        <FlexRender {cell} />
                                    </td>
                                {/each}

                                {#if rows.getAllCells().length === 0}
                                    <td class="">
                                        <div>
                                            <h1>No records available</h1>
                                        </div>
                                    </td>
                                {/if}
                            </tr>
                        {/each}
                    </tbody>
                </table>
            </div>

            <!-- for the table footer here -->
            <div class="flex items-center justify-between gap-10 px-20 py-3">
                <div>
                    <h1 class="first-letter:capitalize font-semibold">
                        showing {table.getPageCount()} of {table.getRowCount()}
                    </h1>
                </div>
                <div class="flex items-center gap-2">
                    <button
                        aria-label="pagination-page-1"
                        title="Previous"
                        onclick={() => table.previousPage()}
                        disabled={!table.getCanPreviousPage()}
                        class="flex items-center justify-center disabled:bg-white/70 rounded-lg px-3 text-sm font-semibold py-2 bg-white text-black cursor-pointer"
                    >
                        <ChevronLeftIcon height="1.3em" />
                        <span class="first-letter:capitalize">prev</span>
                    </button>

                    <button
                        aria-label="pagination-page-1"
                        title="Next"
                        onclick={() => table.nextPage()}
                        disabled={!table.getCanNextPage()}
                        class="flex items-center justify-cneter disabled:bg-white/70 rounded-lg px-3 text-sm font-semibold py-2 bg-white text-black cursor-pointer"
                    >
                        <span class="first-letter:capitalize">next</span>
                        <ChevronRightIcon height="1.3em" />
                    </button>
                </div>

                <!-- for the range selector -->
                <div>
                    <select
                        name=""
                        id=""
                        value={table.atoms.pagination.get().pageSize}
                        onchange={(e) =>
                            table.setPageSize(
                                Number((e.target as HTMLSelectElement).value),
                            )}
                        class="outline-none ring-0 rounded-lg border-none text-black"
                    >
                        {#each pageSizes as size (size)}
                            <option value={size}>Show {size}</option>
                        {/each}
                    </select>
                </div>
            </div>
        </div>
    </div>
</div>
