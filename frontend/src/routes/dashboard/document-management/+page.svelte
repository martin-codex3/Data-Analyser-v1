<script lang="ts">
    import { fade, fly, slide } from "svelte/transition";
    import IconFileCode from "@iconify-svelte/tabler/file-code";
    import IconClose from "@iconify-svelte/tabler/x";

    import { createTable, type ColumnDef } from "@tanstack/svelte-table";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import { features } from "#lib/components/tables/table_features.ts";
    import DataTable from "#lib/components/tables/DataTable.svelte";
    import type { PageProps } from "./$types";
    import type { DocumentResponse } from "#lib/types/documents/document_response.ts";
    import { format, formatISO9075 } from "date-fns";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import IconPencil from "@iconify-svelte/tabler/pencil";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import SvgLoader from "@iconify-svelte/svg-spinners/180-ring";
    import byteSize from "byte-size";
    import IconList from "@iconify-svelte/tabler/layout-list";
    import IconGrid from "@iconify-svelte/tabler/layout-grid";

    const { data, form }: PageProps = $props();

    let isUploadingDocument: boolean = $state(false);

    // opening the file uploading modal
    let toggleFileUpload: boolean = $state(false);

    // for the sample data
    interface Document {
        document_name: string;
        document_type: string;
        document_size: number; // size in bytes
        uploaded_by: string;
        uploaded_date: string;
    }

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
        get data() {
            return data.documents;
        },
    });

    let errorText: string = $state("");

    $effect(() => {
        if (form?.message) {
            errorText = form?.message;
        }

        if (form?.problem?.detail) {
            errorText = form?.problem?.detail;
        }

        if (form?.problem?.title) {
            errorText = form?.problem?.title;
        }
    });
</script>

<div class="h-screen overflow-hidden flex items-center justify-end">
    <!-- for the preview card here -->
    <DataTable {table}>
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
                <div>
                    <button aria-label="list layout"></button>
                </div>
                <button
                    aria-label="add new data"
                    title="New File"
                    onclick={handleOpenFileUploadModal}
                    class="flex items-center justify-center gap-2 font-semibold text-sm py-3 px-3 rounded-full bg-primary-main-blue text-white cursor-pointer transition duration-200"
                >
                    <IconPlus height="1.5em" class="shrink-0" />
                    <span class="first-letter:capitalize">new file</span>
                </button>
            </div>
        </div>
    </DataTable>
</div>

<!-- for the more options -->
{#if toggleFileUpload}
    <div
        in:fade={{ duration: 300 }}
        class="fixed inset-0 h-screen flex items-center justify-center bg-black/10 backdrop-blur-xs px-5"
    >
        <div
            in:fly={{ duration: 300, y: -100 }}
            out:fly={{ duration: 300, y: -100 }}
            class="w-full max-w-sm rounded-4xl bg-primary-main-white px-5 py-4 space-y-8"
        >
            <!-- for the modal headers -->
            <div class="flex items-center justify-between">
                <h1 class="text-xl font-semibold capitalize">upload files</h1>
                <button
                    aria-label="close modal"
                    title="Close Modal"
                    onclick={handleCloseFileUploadModal}
                    class="flex items-center justify-center hover:bg-primary-main-gray rounded-full p-2 transition duration-200 cursor-pointer"
                >
                    <IconClose height="1.3em" class="shrink-0" />
                </button>
            </div>

            <div class="space-y-2">
                <h1 class="text-base">
                    The following are the accepted formats for uploading:
                </h1>
                <ul class="flex flex-wrap gap-2 text-sm">
                    <li
                        class="rounded-md bg-gray-100 px-2.5 py-1 font-medium text-gray-800"
                    >
                        PDF <span class="text-xs text-gray-500">(.pdf)</span>
                    </li>
                    <li
                        class="rounded-md bg-gray-100 px-2.5 py-1 font-medium text-gray-800"
                    >
                        Excel <span class="text-xs text-gray-500">
                            (.xlsx, .xls)
                        </span>
                    </li>
                    <li
                        class="rounded-md bg-gray-100 px-2.5 py-1 font-medium text-gray-800"
                    >
                        CSV <span class="text-xs text-gray-500">(.csv)</span>
                    </li>
                    <li
                        class="rounded-md bg-gray-100 px-2.5 py-1 font-medium text-gray-800"
                    >
                        JSON <span class="text-xs text-gray-500">(.json)</span>
                    </li>
                </ul>
            </div>

            <div>
                <form
                    action="?/uploadDocument"
                    method="POST"
                    enctype="multipart/form-data"
                    use:enhance={() => {
                        isUploadingDocument = true;
                        return async ({ result, update }) => {
                            await update();
                            isUploadingDocument = false;

                            if (result.type === "failure") {
                                toast.error(errorText);
                            }

                            if (result.type === "error") {
                                toast.error(errorText);
                            }

                            if (result.type === "success") {
                                toast.success("Success");
                            }
                        };
                    }}
                >
                    <div class="input__wrapper space-y-7">
                        <div>
                            <TextAreaInput
                                label="Description"
                                name="document_description"
                                id="Description"
                                placeholder="Enter file description..."
                                value=""
                                inputError=""
                            />
                        </div>

                        <div class="flex items-center gap-3">
                            <div>
                                <input
                                    type="file"
                                    name="file"
                                    accept=".pdf,.xlsx,.xls,.csv,.json,application/pdf,application/vnd.openxmlformats-officedocument.spreadsheetml.sheet,application/vnd.ms-excel,text/csv,application/json"
                                    class={[
                                        "outline-none ring-0 border border-gray-200 w-full px-2 py-2 rounded-full",
                                        form?.message
                                            ? "border-red-600 bg-red-50"
                                            : "",
                                    ]}
                                />
                            </div>

                            <button
                                aria-label="upload files"
                                title="Upload files"
                                class="flex items-center justify-center p-3 rounded-full bg-primary-main-blue text-primary-main-white cursor-pointer"
                            >
                                {#if isUploadingDocument}
                                    <SvgLoader
                                        height="1.2em"
                                        class="shrink-0"
                                    />
                                {:else}
                                    <IconPencil
                                        height="1.2em"
                                        class="shrink-0"
                                    />
                                {/if}
                            </button>
                        </div>
                    </div>
                </form>
            </div>
        </div>
    </div>
{/if}
