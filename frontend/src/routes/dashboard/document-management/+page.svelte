<script lang="ts">
    import { createTable, type ColumnDef } from "@tanstack/svelte-table";

    import { features } from "#lib/components/tables/table_features.ts";

    import type { PageProps } from "./$types";
    import type { DocumentResponse } from "#lib/types/documents/document_response.ts";
    import { formatISO9075 } from "date-fns";

    import byteSize from "byte-size";

    import IconArrowsUpDown from "@iconify-svelte/tabler/arrows-up-down";
    import IconSortAscending from "@iconify-svelte/tabler/sort-ascending";
    import IconSortDescending from "@iconify-svelte/tabler/sort-descending";
    import ChevronLeftIcon from "@iconify-svelte/tabler/chevron-left";
    import ChevronRightIcon from "@iconify-svelte/tabler/chevron-right";

    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";
    import { FlexRender } from "@tanstack/svelte-table";
    import UploadDocument from "#lib/components/modals/documents/UploadDocument.svelte";
    import { toast } from "svelte-sonner";
    import { goto } from "$app/navigation";

    let pageSizes: number[] = $state([10, 20, 30, 40, 50]);

    const { data, form }: PageProps = $props();

    // opening the file uploading modal
    let toggleFileUpload: boolean = $state(false);

    const columns: ColumnDef<typeof features, DocumentResponse>[] = [
        {
            accessorKey: "document_name",
            header: "Document name",
            cell: ({ cell, row }) => {
                return `${row.original.document_name.slice(0, 15)}...`;
            },
        },
        {
            accessorKey: "document_type",
            header: "Document type",
            cell: ({ cell, row }) => {
                return `${row.original.document_type.slice(0, 15)}...`;
            },
        },
        {
            accessorKey: "document_size",
            header: "Document size",
            cell: ({ row }) => {
                return byteSize(Number(row.original.document_size));
            },
        },
        {
            accessorKey: "processed_by",
            header: "Processed by",
        },
        {
            accessorKey: "uploaded_date",
            header: "Uploaded date",
            cell: ({ row }) => {
                return formatISO9075(row.original.uploaded_date, {
                    representation: "date",
                });
            },
        },
    ];

    const handleOpenFileUploadModal = () => {
        toggleFileUpload = true;
    };

    const handleCloseFileUploadModal = () => {
        toggleFileUpload = false;
    };

    // the table instance here
    const table = createTable({
        get features() {
            return features;
        },
        get columns() {
            return columns;
        },
        enableMultiRowSelection: false,
        enableRowSelection: true,
        get data() {
            return data.documents;
        },
    });

    const selectedDocument = $derived(table.getSelectedRowModel().rows[0]);

    $effect(() => {
        if (selectedDocument) {
            toast.info(
                `Document ${selectedDocument.original.document_name} selected`,
            );

            goto(
                `/dashboard/document-management/${selectedDocument.original.id}`,
            );
        }
    });
</script>

<div class="h-screen overflow-hidden flex items-center justify-end">
    <!-- for the preview card here -->
    <div
        class={[
            "relative bg-primary-main-white rounded-4xl h-[calc(100vh-1rem)]",
            toggleNavigation.toggle ? "w-full" : "w-full",
        ]}
    >
        <div class="h-full flex flex-col items-stretch justify-between">
            <!-- table header -->
            <div class="flex items-center justify-between px-5 py-5">
                <div class="max-w-xl">
                    <input
                        type="search"
                        class="w-full rounded-xl px-4 py-2 borderborder-gray-300 outline-none ring-0 focus:ring-0 focus:outline-none bg-gray-50"
                        placeholder="search all columns..."
                    />
                </div>

                <div>
                    <button
                        aria-label="new document button"
                        title="New Document"
                        onclick={handleOpenFileUploadModal}
                        class="bg-primary-main-blue cursor-pointer rounded-xl flex items-center justify-center text-blue-50 px-4 py-2"
                    >
                        <span>Add new document</span>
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
                                        class="text-start p-3 font-normal border-b border-b-primary-main-gray cursor-pointer hover:bg-gray-50"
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
                                onclick={rows.getToggleSelectedHandler()}
                                class={[
                                    "relative  text-start cursor-pointer border-b border-primary-main-gray",
                                    rows.getIsSelected()
                                        ? "bg-blue-50 text-blue-950"
                                        : "odd:bg-gray-100 even:bg-primary-main-white",
                                ]}
                            >
                                {#each rows.getAllCells() as cell (cell.id)}
                                    <td class="font-normal p-3 py-3">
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
</div>

<!-- for the more options -->
{#if toggleFileUpload}
    <UploadDocument {form} closeModal={handleCloseFileUploadModal} />
{/if}
