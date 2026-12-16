import type { DocumentResponse } from "#lib/types/documents/document_response.ts";
import { redirect, error } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_API_ENDPOINT } from "$app/env/public";

export const load: PageServerLoad = async ({ locals, fetch, params }) => {
    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;
    const current_id = params?.id;

    // we will fetch all the documents here 
    const response = await fetch(`${PUBLIC_API_ENDPOINT}/documents/${user.id}/document/${current_id}`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "failed to fetch the data");
    }

    const document: DocumentResponse = await response.json();


    return { document }
}