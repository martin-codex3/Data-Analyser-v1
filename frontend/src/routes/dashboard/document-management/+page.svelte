<script lang="ts">
    import { fly, slide } from "svelte/transition";
    import IconFileCode from "@iconify-svelte/tabler/file-code";
    import IconClose from "@iconify-svelte/tabler/x";

    import { createTable, type ColumnDef } from "@tanstack/svelte-table";
    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import { features } from "#lib/components/tables/table_features.ts";
    import DataTable from "#lib/components/tables/DataTable.svelte";
    import type { PageProps } from "./$types";
    import type { DocumentResponse } from "#lib/types/documents/document_response.ts";
    import { format } from "date-fns";
    import IconPlus from "@iconify-svelte/tabler/plus";

    const { data }: PageProps = $props();

    interface Props {
        title: string;
        label: string;
        Icon?: any;
        onClick?: () => void;
    }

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
        },
        {
            accessorKey: "document_size",
            header: "Document size",
        },
        {
            accessorKey: "processed_by",
            header: "Processed by",
        },
        {
            accessorKey: "uploaded_date",
            header: "Uploaded date",
            cell: ({ row }) => {
                return `${format(row.original.uploaded_date, "MM-dd-yyyy")}`;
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
                <button
                    aria-label="refresh data"
                    title="New File"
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
        class="fixed inset-0 h-screen flex items-center justify-center bg-black/10 backdrop-blur-xs px-5"
    >
        <div
            in:fly={{ duration: 300, y: -30 }}
            out:fly={{ duration: 300, y: 30 }}
            class="w-full max-w-md rounded-4xl h-[calc(100vh-10rem)] bg-primary-card-black border border-white/20 shadow-sm px-5 py-4"
        >
            <!-- for the modal headers -->
            <div class="flex items-center justify-between">
                <h1 class="text-xl font-semibold capitalize">upload files</h1>
                <button
                    aria-label="close modal"
                    title="Close Modal"
                    onclick={handleCloseFileUploadModal}
                    class="flex items-center justify-center bg-black rounded-full p-3 cursor-pointer"
                >
                    <IconClose height="1.3em" class="shrink-0" />
                </button>
            </div>

            <!-- for the contents  -->
            <div class="grid grid-cols-2 gap-5">
                <div
                    class="bg-primary-main-black rounded-3xl py-5 space-y-3 flex flex-col items-center justify-center"
                >
                    <IconFileCode height="2em" class="shrink-0" />
                    <h1 class="text-lg">PDF files</h1>
                </div>
            </div>

            <div>
                <form
                    action="?/updloadDocument"
                    method="POST"
                    enctype="multipart/form-data"
                    use:enhance={() => {
                        isUploadingDocument = true;
                        return async ({ result, update }) => {
                            await update();
                            isUploadingDocument = false;

                            if (result.type === "failure") {
                                toast.error;
                            }
                        };
                    }}
                ></form>
            </div>
        </div>
    </div>
{/if}
