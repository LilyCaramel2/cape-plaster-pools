# HubSpot lead intake and Cloudflare Pages deployment checklist

## Source status

`functions/api/lead.js` contains the server-side lead handler. The handler validates the origin, request size, required fields and approved service values. The handler creates a HubSpot contact, creates a deal, and associates the deal with the contact.

The HubSpot access token remains outside public HTML and JavaScript. Cloudflare Pages secrets provide the token and pipeline settings at runtime.

## Required HubSpot setup

Create a HubSpot private app with contact and deal write scopes. Create the following custom contact properties: `cpp_service`, `cpp_project_message`, `cpp_preferred_timing`, `cpp_photo_links`, and `cpp_lead_source`. Create matching deal properties for `cpp_service`, `cpp_suburb`, `cpp_preferred_timing`, and `cpp_photo_links`.

Create or confirm the sales pipeline. Record the pipeline ID and the stage ID for `New enquiry`. Record the owner ID when automatic assignment is required.

## Required Cloudflare Pages variables

Set the following values under the Cloudflare Pages project settings. Use encrypted secrets for the access token.

```text
HUBSPOT_ACCESS_TOKEN=<private app token>
HUBSPOT_PIPELINE_ID=<pipeline id>
HUBSPOT_NEW_LEAD_STAGE=<new enquiry stage id>
HUBSPOT_OWNER_ID=<optional owner id>
SITE_ORIGIN=https://www.capeplasterandpools.co.za
```

## Pages Function route

The file path maps to the route `/api/lead`. A front-end quote form must send a JSON `POST` request with `Content-Type: application/json` and the fields `firstName`, `lastName`, `email`, `phone`, `suburb`, `service`, `message`, `preferredTiming`, and `photoLinks`.

A hidden `website` honeypot field supports basic bot filtering. Cloudflare Turnstile can be added before production launch when a site key and secret are available.

## Deployment sequence

1. Add the function and the front-end form in the same branch.
2. Add Cloudflare secrets through the Pages dashboard or deployment environment.
3. Deploy the branch to a Cloudflare preview.
4. Submit a test lead with a dedicated test email address.
5. Confirm contact creation in HubSpot.
6. Confirm deal creation in the correct pipeline and stage.
7. Confirm contact and deal association.
8. Test validation failures, disallowed origins and oversized requests.
9. Test the production domain after the live domain becomes available.
10. Record deployment URL, test timestamp and HubSpot record IDs in agents-board Issue #2.

## Current verification

Source syntax passes `node --check`. Live Cloudflare and HubSpot verification remains account-dependent. No production token belongs in the repository.
