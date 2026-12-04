export interface DocumentResponse {
    id: string,
    document_name: string,
    document_size: string,
    document_type: string,
    document_version: string,
    document_status: string,
    document_description: string,
    processed_by: string,
    processing_starts_at: string | undefined
    processing_ends_at: string | undefined
    content_type: string
    document_path: string
    uploaded_date: string | undefined
    updated_date: string | undefined
}