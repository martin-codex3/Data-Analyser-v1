import { error, fail, redirect, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_API_ENDPOINT } from "$app/env/public";
import type { DocumentResponse } from "#lib/types/documents/document_response.ts";
import type { ValidationErrors } from "#lib/types/validations/validation_errors.ts";

export const load: PageServerLoad = async ({ locals, fetch }) => {
    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;

    // we will fetch all the documents here 
    const response = await fetch(`${PUBLIC_API_ENDPOINT}/documents/${user.id}`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "failed to fetch the data");
    }

    const documents: DocumentResponse[] = await response.json();


    return { documents }


}

export const actions: Actions = {
    uploadDocument: async ({ locals, fetch, request }) => {
        const user = locals.user;

        if (!user) {
            redirect(307, "/");
        }

        const access_token = locals.token;

        const data = await request.formData();

        const document_description = data.get("document_description")?.toString().trim() ?? "";
        const file = data.get("file");

        if (!(file instanceof File) || file.size === 0) {
            return fail(422, { message: "Select a file first" });
        }

        const fileData = new FormData();

        fileData.append("file", file, file.name);
        fileData.append("document_description", document_description)


        const response = await fetch(`${PUBLIC_API_ENDPOINT}/documents/upload/${user.id}`, {
            method: "POST",
            headers: {
                "Authorization": `Bearer ${access_token}`
            },
            body: fileData
        });

        if (!response.ok) {
            const problem: ValidationErrors = await response.json();
            console.log(fileData);
            return fail(response.status, { problem });
        }

        return { success: true }
    }
}