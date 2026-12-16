<script lang="ts">
    import type { PageProps } from "./$types";

    const { data }: PageProps = $props();
</script>

<div class="h-screen overflow-hidden flex items-center justify-center">
    <div class="grid grid-cols-12 gap-3 h-[calc(100vh-1rem)] w-full">
        <div class="col-span-8 bg-primary-main-white"></div>

        <!-- for the document details here -->
        <div class="col-span-4 bg-primary-main-white rounded-4xl">
            <!-- for the details header -->
            <div class="px-3 py-4 rounded-tl-4xl">
                <div class="bg-gray-100 rounded-xl px-3 py-2 space-y-2">
                    <h1 class="text-xl font-primary-main-medium">
                        {data.document.document_name.slice(0, 30)}
                    </h1>
                    <h1>{data.document.processed_by}</h1>
                    <p>{data.document.document_version}</p>
                </div>
            </div>
        </div>
    </div>
</div>
