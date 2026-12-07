<script lang="ts">
    import LayoutDashboardIcon from "@iconify-svelte/tabler/layout-dashboard";
    import FolderKanbanIcon from "@iconify-svelte/tabler/folder";
    import FolderIcon from "@iconify-svelte/tabler/folder";
    import DatabaseIcon from "@iconify-svelte/tabler/database";
    import ChartBarIcon from "@iconify-svelte/tabler/chart-bar";
    import RobotIcon from "@iconify-svelte/tabler/robot";
    import FileReportIcon from "@iconify-svelte/tabler/file-report";
    import UsersIcon from "@iconify-svelte/tabler/users";
    import MessageCircleIcon from "@iconify-svelte/tabler/message-circle";
    import CpuIcon from "@iconify-svelte/tabler/cpu";
    import SettingsIcon from "@iconify-svelte/tabler/settings";
    import ShieldCheckIcon from "@iconify-svelte/tabler/shield-check";
    import ChevronRightIcon from "@iconify-svelte/tabler/chevron-right";

    import type { LayoutProps } from "./$types";
    import { page } from "$app/state";
    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";
    import ClosePanelIcon from "@iconify-svelte/tabler/menu-2";
    import IconLayoutSidebarRightCollapse from "@iconify-svelte/tabler/layout-sidebar-right-collapse";
    import { PUBLIC_API_ENDPOINT } from "$app/env/public";
    import { fly } from "svelte/transition";

    let { children, data }: LayoutProps = $props();

    interface Props {
        to: string;
        label: string;
        icon: any;
    }

    const mainLinks: Props[] = $state([
        {
            to: "/dashboard",
            label: "Dashboard",
            icon: LayoutDashboardIcon,
        },
        {
            to: "/dashboard/document-management",
            label: "Document management",
            icon: FolderKanbanIcon,
        },
        {
            to: "/dashboard/projects",
            label: "Projects & folders",
            icon: FolderIcon,
        },
        {
            to: "/dashboard/datasets",
            label: "Datasets",
            icon: DatabaseIcon,
        },
        {
            to: "/dashboard/analyses",
            label: "Analyses",
            icon: ChartBarIcon,
        },

        {
            to: "/dashboard/reports",
            label: "Reports",
            icon: FileReportIcon,
        },
        {
            to: "/dashboard/team-members",
            label: "Team members",
            icon: UsersIcon,
        },
        {
            to: "/dashboard/comments-activity",
            label: "Comments and activity",
            icon: MessageCircleIcon,
        },

        {
            to: "/dashboard/workspace-settings",
            label: "Workspace settings",
            icon: SettingsIcon,
        },
        {
            to: "/dashboard/security",
            label: "Security & audit logs",
            icon: ShieldCheckIcon,
        },
    ]);

    const handleToggleNavigation = () => {
        toggleNavigation.toggle = !toggleNavigation.toggle;
        console.log(toggleNavigation.toggle);
    };

    const abbreviatedName = $derived((word: string) => {
        if (!word) {
            return;
        }
        let words = word.split(" ");

        return words
            .map((e) => e[0])
            .join("")
            .toUpperCase();
    });

    // for the collapsed navigation
    const collapsedLinks: Props[] = $derived([
        {
            to: "/dashboard",
            label: "Dashboard",
            icon: LayoutDashboardIcon,
        },
        {
            to: "/dashboard/document-management",
            label: "Document management",
            icon: FolderKanbanIcon,
        },
        {
            to: "/dashboard/projects",
            label: "Projects & folders",
            icon: FolderIcon,
        },
        {
            to: "/dashboard/datasets",
            label: "Datasets",
            icon: DatabaseIcon,
        },
        {
            to: "/dashboard/analyses",
            label: "Analyses",
            icon: ChartBarIcon,
        },
    ]);
</script>

<svelte:head>
    <title>Dashboard</title>
</svelte:head>

{#if toggleNavigation.toggle}
    <nav
        class="fixed h-[calc(100vh)] bg-primary-main-white w-90 overflow-hidden flex flex-col items-stretch space-y-5 py-3 px-3"
    >
        <div class="main__app__logo px-3 flex items-center justify-between">
            <h1>site logo</h1>

            <button
                aria-label="toggle navigation"
                title="Close"
                onclick={handleToggleNavigation}
                class="flex items-center justify-center p-2 cursor-pointer bg-primary-slight-black rounded-full"
            >
                <ClosePanelIcon height="1.3em" class="shrink-0" />
            </button>
        </div>

        <!-- for the app links -->
        <div class="h-full overflow-auto scrollbar-thin px-3">
            <ul class="space-y-3">
                {#each mainLinks as link}
                    <li class="w-full">
                        <a
                            href={link.to}
                            title={link.label}
                            class={[
                                "flex items-center w-full gap-3 hover:bg-primary-blue-accent hover:text-primary-deep-blue rounded-full py-2 px-2 transiion duration-200 first-letter:capitalize",
                                page.url.pathname === link.to
                                    ? "bg-blue-300 text-primary-deep-blue"
                                    : "",
                            ]}
                        >
                            <link.icon height="1.5em" class="shrink-0" />
                            <span>{link.label}</span>
                        </a>
                    </li>
                {/each}
            </ul>
        </div>
    </nav>
{:else}
    <nav class="fixed h-screen w-20 flex items-center justify-center">
        <div
            class="border border-gray-200/10 rounded-xl px-4 bg-primary-slight-black h-[calc(100vh-3rem)] py-4 overflow-hidden flex flex-col items-center justify-between gap-4"
        >
            <!-- for the logo -->
            <div class="">
                <button
                    aria-label="close panel"
                    title="Close Panel"
                    onclick={handleToggleNavigation}
                    class="flex items-center justify-center cursor-pointer bg-black rounded-full p-3"
                >
                    <IconLayoutSidebarRightCollapse
                        height="1.5em"
                        class="shrink-0"
                    />
                </button>
            </div>

            <!-- for the links -->
            <div class="overflow-auto scrollbar-none">
                <ul class="space-y-3">
                    {#each collapsedLinks as link (link)}
                        <li>
                            <a
                                href={link.to}
                                title={link.label}
                                class={[
                                    "flex items-center justify-center hover:bg-black p-3 rounded-full transition duration-200",
                                    page.url.pathname.startsWith(link.to)
                                        ? "bg-black"
                                        : "",
                                ]}
                            >
                                <link.icon height="1.5em" class="shrink-0" />
                            </a>
                        </li>
                    {/each}
                </ul>
            </div>

            <!-- for the bottom stuff here -->
            <div>
                <a href="/dashboard/account-profile">
                    <img
                        src={`${PUBLIC_API_ENDPOINT}${data.user.profile_image_url}`}
                        alt="Profile"
                        class="h-10 w-10 border-none rounded-full shrink-0"
                    />
                </a>
            </div>
        </div>
    </nav>
{/if}

<main class={[toggleNavigation.toggle ? "ms-90 px-5" : "ms-20 px-5"]}>
    <section>
        {@render children()}
    </section>
</main>
