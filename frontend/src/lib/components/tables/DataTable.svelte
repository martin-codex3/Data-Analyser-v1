<script lang="ts">
    import IconArrowsUpDown from "@iconify-svelte/tabler/arrows-up-down";
    import IconSortAscending from "@iconify-svelte/tabler/sort-ascending";
    import IconSortDescending from "@iconify-svelte/tabler/sort-descending";
    import ReloadIcon from "@iconify-svelte/tabler/reload";
    import ChevronLeftIcon from "@iconify-svelte/tabler/chevron-left";
    import ChevronRightIcon from "@iconify-svelte/tabler/chevron-right";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";
    import { FlexRender } from "@tanstack/svelte-table";

    const { table } = $props();
    let pageSizes: number[] = $state([10, 20, 30, 40, 50]);
</script>

<div
    class={[
        "relative bg-primary-main-white rounded-4xl h-[calc(100vh-2rem)]",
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
                    class="w-full border outline-none px-3 py-2 bg-transparent rounded-full border-gray-400 ring-0"
                />
            </div>

            <div class="flex items-center gap-3">
                <button
                    aria-label="refresh data"
                    title="New File"
                    class="flex items-center justify-center gap-2 font-semibold text-sm py-2 px-3 rounded-full bg-primary-main-blue text-white cursor-pointer transition duration-200"
                >
                    <IconPlus height="1.5em" class="shrink-0" />
                    <span class="first-letter:capitalize">new file</span>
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
                                    class="text-start p-4 font-normal border-b border-b-primary-main-gray cursor-pointer hover:bg-gray-50"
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
                            class="relative odd:bg-gray-100 text-start border-b border-primary-main-gray"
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
                    class="flex items-center justify-center disabled:bg-primary-main-gray rounded-lg px-3 text-sm font-semibold py-2 bg-primary-blue-accent cursor-pointer"
                >
                    <ChevronLeftIcon height="1.3em" />
                    <span class="first-letter:capitalize">prev</span>
                </button>

                <button
                    aria-label="pagination-page-1"
                    title="Next"
                    onclick={() => table.nextPage()}
                    disabled={!table.getCanNextPage()}
                    class="flex items-center justify-cneter disabled:bg-primary-main-gray rounded-lg px-3 text-sm font-semibold py-2 bg-white text-black cursor-pointer"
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
                    class="outline-none ring-0 rounded-lg border-none bg-primary-main-gray"
                >
                    {#each pageSizes as size (size)}
                        <option value={size}>Show {size}</option>
                    {/each}
                </select>
            </div>
        </div>
    </div>
</div>
