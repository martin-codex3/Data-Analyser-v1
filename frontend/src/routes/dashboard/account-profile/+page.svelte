<script lang="ts">
    import type { PageProps } from "./$types";
    import UserIcon from "@iconify-svelte/tabler/user";
    import MailIcon from "@iconify-svelte/tabler/mail";
    import PhoneIcon from "@iconify-svelte/tabler/phone";
    import AtIcon from "@iconify-svelte/tabler/at";
    import CircleCheckIcon from "@iconify-svelte/tabler/circle-check";
    import CalendarIcon from "@iconify-svelte/tabler/calendar";
    import FileDescriptionIcon from "@iconify-svelte/tabler/file-description";
    import ProfileCard from "#lib/components/cards/ProfileCard.svelte";
    import { formatISO9075 } from "date-fns";
    import UpdateProfile from "#lib/components/modals/profiles/UpdateProfile.svelte";
    import SelectorIcon from "@iconify-svelte/tabler/selector";
    import PictureIcon from "@iconify-svelte/tabler/photo";
    import { PUBLIC_API_ENDPOINT } from "$app/env/public";
    import UploadProfilePicture from "#lib/components/modals/profiles/UploadProfilePicture.svelte";
    import { fade, fly } from "svelte/transition";
    import CancelIcon from "@iconify-svelte/tabler/x";

    // for the buttons
    import BuildingStoreIcon from "@iconify-svelte/tabler/building-store";
    import LockIcon from "@iconify-svelte/tabler/lock";
    import PaletteIcon from "@iconify-svelte/tabler/palette";
    import LogoutIcon from "@iconify-svelte/tabler/logout";
    import TrashIcon from "@iconify-svelte/tabler/trash";
    import { goto } from "$app/navigation";

    const { data, form }: PageProps = $props();

    interface Props {
        title: string;
        description: string;
        icon: any;
        value: string | undefined | boolean | object;
        name: string;
    }

    const formattedDate = $derived(() => {
        return formatISO9075(data.user.account_created_at, {
            format: "extended",
        });
    });

    const profileData: Props[] = $derived([
        {
            title: "First Name",
            description: "The name for the account",
            icon: UserIcon,
            value: data.user.first_name,
            name: "first_name",
        },
        {
            title: "Last Name",
            description: "The name for the account",
            icon: UserIcon,
            value: data.user.last_name,
            name: "last_name",
        },
        {
            title: "Email",
            description: "The email for the account",
            icon: MailIcon,
            value: data.user.email,
            name: "email",
        },
        {
            title: "phone number",
            description: "Current phone",
            icon: PhoneIcon,
            value: data.user.phone_number,
            name: "phone_number",
        },
        {
            title: "Username",
            description: "Name to display on profile",
            icon: AtIcon,
            value: data.user.username ?? "Not set",
            name: "username",
        },
        {
            title: "Email verified",
            description: "Email verification",
            icon: CircleCheckIcon,
            value: data.user.is_email_verified ?? "Not set",
            name: "is_email_verified",
        },
        {
            title: "Account created at",
            description: "Account creation date",
            icon: CalendarIcon,
            value: formattedDate() ?? "Not set",
            name: "account_created_at",
        },
        {
            title: "Bio",
            description: "User biography",
            icon: FileDescriptionIcon,
            value: data.user.bio ?? "Not set",
            name: "bio",
        },
    ]);

    const truncatedDescription = $derived(() => {
        return data.user?.bio?.slice(0, 30);
    });

    let openModal: boolean = $state(false);
    // for the field values
    let fieldName: string = $state("");
    let fieldValue: String | undefined | boolean | object = $state("");
    let fieldLabel: string = $state("");
    // for opening the more options

    let isOpeningOptions: boolean = $state(false);

    // for uploading the profile photo
    let openProfileModal: boolean = $state(false);

    const handleOpenModal = (
        name: string,
        value: string | undefined | boolean | object,
        label: string,
    ) => {
        openModal = true;
        fieldValue = value;
        fieldName = name;
        fieldLabel = label;
    };

    const handleCloseModal = () => {
        openModal = false;
    };

    // for the more options modal
    const handleOpenMoreOptions = () => {
        isOpeningOptions = true;
    };

    const handleCloseMoreOptions = () => {
        isOpeningOptions = false;
    };

    const handleOpenUploadProfileModal = () => {
        openProfileModal = true;
    };

    const closeOpenUploadProfileModal = () => {
        openProfileModal = false;
    };
</script>

<div class="relative h-screen flex items-center justify-center overflow-hidden">
    <div
        class="bg-primary-main-white w-full max-w-4xl px-5 py-5 rounded-4xl h-[calc(100vh-2rem)]"
    >
        <div class="h-full overflow-auto scrollbar-thin space-y-10 px-5">
            <!-- for the main header -->
            <div class="flex items-center justify-between">
                <div class="flex items-center gap-5">
                    <img
                        src={`${PUBLIC_API_ENDPOINT}${data.user.profile_image_url}`}
                        alt="Profile"
                        class="h-32 w-32 border-none rounded-full shrink-0"
                    />
                    <div class="space-y-3">
                        <div>
                            <h1 class="capitalize text-lg font-semibold">
                                {data.user.first_name}
                            </h1>
                            <p>{data.user.email}</p>
                        </div>
                        <form action="">
                            <button
                                aria-label="uploading profile pictures"
                                title="Upload Profile"
                                onclick={handleOpenUploadProfileModal}
                                class="flex items-center gap-2 justify-center cursor-pointer hover:opacity-80 transition duration-200 bg-green-100 text-green-900 rounded-full px-4 py-2"
                            >
                                <PictureIcon height="1.5em" class="shrink-0" />
                                <span>upload profile</span>
                            </button>
                        </form>
                    </div>
                </div>

                <div class="">
                    <button
                        aria-label="open options"
                        title="More Options"
                        onclick={handleOpenMoreOptions}
                        class="flex items-center justify-center cursor-pointer p-3 rounded-full bg-primary-main-gray hover:ring-1 transition duration-200"
                    >
                        <SelectorIcon height="1.5em" class="shrink-0" />
                    </button>
                </div>
            </div>

            <!-- for the main content here  -->
            <div class="space-y-1">
                {#each profileData as profile, index}
                    <ProfileCard
                        Icon={profile.icon}
                        title={profile.title}
                        description={profile.description}
                        value={profile.title === "Bio"
                            ? truncatedDescription()
                            : profile.value}
                        {index}
                        length={profileData.length}
                        name={profile.name}
                        openModal={() =>
                            handleOpenModal(
                                profile.name,
                                profile.value,
                                profile.title,
                            )}
                    />
                {/each}
            </div>
        </div>
    </div>
</div>

{#if openModal}
    <UpdateProfile
        name={fieldName}
        value={fieldValue}
        label={fieldLabel}
        closeModal={handleCloseModal}
        {form}
    />
{/if}

<!-- for the other options -->
{#if isOpeningOptions}
    <div
        in:fade={{ duration: 300 }}
        out:fade={{ duration: 300 }}
        class="fixed flex items-center justify-center inset-0 z-100 bg-black/20"
    >
        <div
            in:fly={{ y: -50, duration: 300 }}
            class="w-full max-w-sm rounded-4xl bg-primary-main-white px-5 py-5 space-y-7"
        >
            <div class="space-y-4">
                <div class="flex items-center justify-between">
                    <h1 class="text-xl font-semibold first-letter:capitalize">
                        more options
                    </h1>

                    <button
                        aria-label="button to close modal"
                        onclick={handleCloseMoreOptions}
                        class="flex items-center justfiy-center cursor-pointer hover:bg-primary-main-gray rounded-full transition duration-300 p-2"
                    >
                        <CancelIcon height="1.3em" class="shrink-0" />
                    </button>
                </div>
                <!-- for the contents -->
                <div class="space-y-1">
                    <button
                        aria-label="manage your business"
                        title="Manage your business"
                        onclick={() => goto("/dashboard/organisation-profile")}
                        class="flex items-center gap-2.5 cursor-pointer hover:bg-primary-blue-accent hover:text-primary-deep-blue transition duration-200 p-2 w-full rounded-full"
                    >
                        <BuildingStoreIcon height="1.25em" class="shrink-0" />
                        <span class="first-letter:capitalize">
                            manage your business
                        </span>
                    </button>

                    <button
                        aria-label="update your password"
                        title="Update your password"
                        class="flex items-center gap-2.5 cursor-pointer hover:bg-primary-blue-accent hover:text-primary-deep-blue transition duration-200 p-2 w-full rounded-full"
                    >
                        <LockIcon height="1.25em" class="shrink-0" />
                        <span class="first-letter:capitalize">
                            update your password
                        </span>
                    </button>

                    <button
                        aria-label="themes and colors"
                        title="Themes and colors"
                        class="flex items-center gap-2.5 cursor-pointer hover:bg-primary-blue-accent hover:text-primary-deep-blue transition duration-200 p-2 w-full rounded-full"
                    >
                        <PaletteIcon height="1.25em" class="shrink-0" />
                        <span class="first-letter:capitalize">
                            themes and colors
                        </span>
                    </button>

                    <button
                        aria-label="log out"
                        title="Log out"
                        class="flex items-center gap-2.5 cursor-pointer hover:bg-primary-blue-accent hover:text-primary-deep-blue transition duration-200 p-2 w-full rounded-full"
                    >
                        <LogoutIcon height="1.25em" class="shrink-0" />
                        <span class="first-letter:capitalize">log out</span>
                    </button>

                    <button
                        aria-label="delete account"
                        title="Delete account"
                        class="flex items-center gap-2.5 cursor-pointer hover:bg-primary-blue-accent hover:text-primary-deep-blue transition duration-200 p-2 w-full rounded-full"
                    >
                        <TrashIcon height="1.25em" class="shrink-0" />
                        <span class="first-letter:capitalize">
                            delete account
                        </span>
                    </button>
                </div>
            </div>
        </div>
    </div>
{/if}

<!-- for uploading the profile image here -->
{#if openProfileModal}
    <UploadProfilePicture
        user={data.user}
        closeModal={closeOpenUploadProfileModal}
        {form}
    />
{/if}
