<script lang="ts">
    import IconPlus from "@iconify-svelte/tabler/plus";
    import IconClose from "@iconify-svelte/tabler/x";
    import IconPencil from "@iconify-svelte/tabler/pencil";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import SvgLoader from "@iconify-svelte/svg-spinners/180-ring";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import { fade, fly } from "svelte/transition";
    import type { FormResponse } from "#lib/types/forms/form_response.ts";

    interface Props {
        closeModal: () => void;
        form: FormResponse | null;
    }

    let { closeModal, form }: Props = $props();

    let isUploadingDocument: boolean = $state(false);

    let errorText: string = $state("");

    $effect(() => {
        if (form?.message) {
            errorText = form?.message;
        }

        if (form?.problem?.detail) {
            errorText = form.problem.detail;
        }

        if (form?.problem?.title) {
            errorText = form?.problem?.title;
        }
    });

    const fieldError = $derived((field: string) => {
        return form?.problem?.errors?.find((e) => field === e.pointer);
    });
</script>

<div>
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
                    onclick={closeModal}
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
                                inputError={fieldError("#/document_description")
                                    ?.detail}
                            />
                        </div>

                        <div class="flex items-center gap-3">
                            <div>
                                <input
                                    type="file"
                                    name="file"
                                    accept=".pdf,application/pdf"
                                    class={[
                                        "outline-none ring-0 border border-gray-200 w-full px-3 py-3 rounded-full",
                                        form?.message
                                            ? "border-red-600 bg-red-50"
                                            : "",
                                        fieldError("#/file")?.detail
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
</div>
