<script lang="ts">
    import AddIcon from "@iconify-svelte/tabler/plus";
    import CancelIcon from "@iconify-svelte/tabler/x";
    import { fly, slide } from "svelte/transition";
    import IconFileTypePdf from "@iconify-svelte/tabler/file-type-pdf";
    import IconFileWord from "@iconify-svelte/tabler/file-word";
    import IconFileSpreadsheet from "@iconify-svelte/tabler/file-spreadsheet";
    import IconFileCode from "@iconify-svelte/tabler/file-code";
    import IconPhoto from "@iconify-svelte/tabler/photo";
    import DotsIcon from "@iconify-svelte/tabler/dots-vertical";
    import IconArrowsUpDown from "@iconify-svelte/tabler/arrows-up-down";
    import IconSortAscending from "@iconify-svelte/tabler/sort-ascending";
    import IconSortDescending from "@iconify-svelte/tabler/sort-descending";
    import ReloadIcon from "@iconify-svelte/tabler/reload";
    import FilterIcon from "@iconify-svelte/tabler/filter";
    import ChevronLeftIcon from "@iconify-svelte/tabler/chevron-left";
    import ChevronRightIcon from "@iconify-svelte/tabler/chevron-right";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import IconClose from "@iconify-svelte/tabler/x";

    import {
        columnFilteringFeature,
        createFilteredRowModel,
        createPaginatedRowModel,
        createSortedRowModel,
        createTable,
        filterFn_includesString,
        FlexRender,
        globalFilteringFeature,
        rowPaginationFeature,
        rowSortingFeature,
        sortFn_alphanumeric,
        sortFn_datetime,
        sortFn_text,
        tableFeatures,
        type ColumnDef,
    } from "@tanstack/svelte-table";
    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";

    interface Props {
        title: string;
        label: string;
        Icon?: any;
        onClick?: () => void;
    }

    // for the sample data
    interface Document {
        document_name: string;
        document_type: string;
        document_size: number; // size in bytes
        uploaded_by: string;
        uploaded_date: string;
    }

    const document_data: Document[] = $derived([
        {
            document_name: "Q4_Financial_Report.pdf",
            document_type: "pdf",
            document_size: 2458624,
            uploaded_by: "Chisomo Banda",
            uploaded_date: "2026-11-24",
        },
        {
            document_name: "Vendor_Contract_2026.docx",
            document_type: "word",
            document_size: 842752,
            uploaded_by: "Thandiwe Phiri",
            uploaded_date: "2026-11-23",
        },
        {
            document_name: "Inventory_Stock_Nov.xlsx",
            document_type: "excel",
            document_size: 1572864,
            uploaded_by: "Kondwani Mwale",
            uploaded_date: "2026-11-23",
        },
        {
            document_name: "Invoice_Feed_Batch_88.xml",
            document_type: "xml",
            document_size: 194560,
            uploaded_by: "Madalitso Nyirenda",
            uploaded_date: "2026-11-22",
        },
        {
            document_name: "Site_Inspection_01.jpg",
            document_type: "image",
            document_size: 3145728,
            uploaded_by: "Chimwemwe Gondwe",
            uploaded_date: "2026-11-22",
        },
        {
            document_name: "Compliance_Policy_v3.pdf",
            document_type: "pdf",
            document_size: 1126400,
            uploaded_by: "Tadala Tembo",
            uploaded_date: "2026-11-21",
        },
        {
            document_name: "Onboarding_Checklist.docx",
            document_type: "word",
            document_size: 419840,
            uploaded_by: "Yamikani Chirwa",
            uploaded_date: "2026-11-21",
        },
        {
            document_name: "Regional_Sales_Targets.xlsx",
            document_type: "excel",
            document_size: 962560,
            uploaded_by: "Chisomo Banda",
            uploaded_date: "2026-11-20",
        },
        {
            document_name: "ERP_Export_Orders.xml",
            document_type: "xml",
            document_size: 524288,
            uploaded_by: "Kondwani Mwale",
            uploaded_date: "2026-11-20",
        },
        {
            document_name: "Warehouse_Layout_Plan.png",
            document_type: "image",
            document_size: 2097152,
            uploaded_by: "Chimwemwe Gondwe",
            uploaded_date: "2026-11-19",
        },
        {
            document_name: "Tax_Clearance_Certificate.pdf",
            document_type: "pdf",
            document_size: 737280,
            uploaded_by: "Thandiwe Phiri",
            uploaded_date: "2026-11-19",
        },
        {
            document_name: "Project_Proposal_Draft.docx",
            document_type: "word",
            document_size: 1280000,
            uploaded_by: "Tadala Tembo",
            uploaded_date: "2026-11-18",
        },
        {
            document_name: "Payroll_Summary_Oct.xlsx",
            document_type: "excel",
            document_size: 688128,
            uploaded_by: "Madalitso Nyirenda",
            uploaded_date: "2026-11-18",
        },
        {
            document_name: "Payment_Gateway_Log.xml",
            document_type: "xml",
            document_size: 311296,
            uploaded_by: "Yamikani Chirwa",
            uploaded_date: "2026-11-17",
        },
        {
            document_name: "Signed_Receipt_Scan.jpg",
            document_type: "image",
            document_size: 1474560,
            uploaded_by: "Chisomo Banda",
            uploaded_date: "2026-11-17",
        },
        {
            document_name: "Annual_Audit_Guidelines.pdf",
            document_type: "pdf",
            document_size: 3670016,
            uploaded_by: "Thandiwe Phiri",
            uploaded_date: "2026-11-16",
        },
        {
            document_name: "Meeting_Minutes_Nov15.docx",
            document_type: "word",
            document_size: 358400,
            uploaded_by: "Kondwani Mwale",
            uploaded_date: "2026-11-15",
        },
        {
            document_name: "Supplier_Price_List.xlsx",
            document_type: "excel",
            document_size: 1048576,
            uploaded_by: "Chimwemwe Gondwe",
            uploaded_date: "2026-11-15",
        },
        {
            document_name: "Config_Schema_v2.xml",
            document_type: "xml",
            document_size: 131072,
            uploaded_by: "Tadala Tembo",
            uploaded_date: "2026-11-14",
        },
        {
            document_name: "Equipment_Photo_Front.webp",
            document_type: "image",
            document_size: 983040,
            uploaded_by: "Madalitso Nyirenda",
            uploaded_date: "2026-11-14",
        },
        {
            document_name: "Service_Level_Agreement.pdf",
            document_type: "pdf",
            document_size: 1843200,
            uploaded_by: "Yamikani Chirwa",
            uploaded_date: "2026-11-13",
        },
        {
            document_name: "SOP_Safety_Procedures.docx",
            document_type: "word",
            document_size: 921600,
            uploaded_by: "Chisomo Banda",
            uploaded_date: "2026-11-12",
        },
        {
            document_name: "Expense_Tracker_2026.xlsx",
            document_type: "excel",
            document_size: 1351680,
            uploaded_by: "Thandiwe Phiri",
            uploaded_date: "2026-11-12",
        },
        {
            document_name: "Customs_Manifest_402.xml",
            document_type: "xml",
            document_size: 466944,
            uploaded_by: "Kondwani Mwale",
            uploaded_date: "2026-11-11",
        },
        {
            document_name: "Fleet_Vehicle_Damage.jpg",
            document_type: "image",
            document_size: 2621440,
            uploaded_by: "Chimwemwe Gondwe",
            uploaded_date: "2026-11-10",
        },
        {
            document_name: "Insurance_Policy_Schedule.pdf",
            document_type: "pdf",
            document_size: 2211840,
            uploaded_by: "Tadala Tembo",
            uploaded_date: "2026-11-09",
        },
        {
            document_name: "Client_Brief_Template.docx",
            document_type: "word",
            document_size: 512000,
            uploaded_by: "Madalitso Nyirenda",
            uploaded_date: "2026-11-08",
        },
        {
            document_name: "Quarterly_Budget_Forecast.xlsx",
            document_type: "excel",
            document_size: 1769472,
            uploaded_by: "Yamikani Chirwa",
            uploaded_date: "2026-11-07",
        },
        {
            document_name: "Accounting_Journal_Sync.xml",
            document_type: "xml",
            document_size: 614400,
            uploaded_by: "Chisomo Banda",
            uploaded_date: "2026-11-06",
        },
        {
            document_name: "Office_Badge_Sample.png",
            document_type: "image",
            document_size: 786432,
            uploaded_by: "Thandiwe Phiri",
            uploaded_date: "2026-11-05",
        },
    ]);

    const uploadOptions: Props[] = $derived([
        {
            title: "PDF Document",
            label: "Upload PDF (.pdf)",
            Icon: IconFileTypePdf,
            accept: ".pdf,application/pdf",
        },
        {
            title: "Word Document",
            label: "Upload Word (.doc, .docx)",
            Icon: IconFileWord,
            accept: ".doc,.docx,application/msword,application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        },
        {
            title: "Excel Spreadsheet",
            label: "Upload Excel (.xls, .xlsx)",
            Icon: IconFileSpreadsheet,
            accept: ".xls,.xlsx,application/vnd.ms-excel,application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        },
        {
            title: "XML File",
            label: "Upload XML (.xml)",
            Icon: IconFileCode,
            accept: ".xml,application/xml,text/xml",
        },
        {
            title: "Image",
            label: "Upload Image (PNG, JPG, WebP)",
            Icon: IconPhoto,
            accept: "image/*",
        },
    ]);

    // for the sample tanstack table here
    const features = tableFeatures({
        columnFilteringFeature,
        globalFilteringFeature,
        rowSortingFeature,
        rowPaginationFeature,
        sortedRowModel: createSortedRowModel(),
        filteredRowModel: createFilteredRowModel(),
        paginatedRowModel: createPaginatedRowModel(),
        sortFns: {
            alphanumeric: sortFn_alphanumeric,
            text: sortFn_text,
            datetime: sortFn_datetime,
        },
        filterFns: {
            includesString: filterFn_includesString,
        },
    });

    const columns: ColumnDef<typeof features, Document>[] = [
        {
            accessorKey: "document_name",
            header: "Document name",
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
            accessorKey: "uploaded_by",
            header: "Uploaded by",
        },
        {
            accessorKey: "uploaded_date",
            header: "Uploaded date",
        },
    ];

    // for toggling the main options here
    let toggleRow: boolean = $state(false);

    // the table instance here
    const table = createTable({
        features,
        columns,
        get data() {
            return document_data;
        },
        globalFilterFn: "includesString",
    });

    // for the page sizes
    let pageSizes: number[] = $state([10, 20, 30, 40, 50]);
    let isUploadingDocument: boolean = $state(false);

    // opening the file uploading modal
    let toggleFileUpload: boolean = $state(false);

    const handleOpenFileUploadModal = () => {
        toggleFileUpload = true;
    };

    const handleCloseFileUploadModal = () => {
        toggleFileUpload = false;
    };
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
                        onclick={handleOpenFileUploadModal}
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
