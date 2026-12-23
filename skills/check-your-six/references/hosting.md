# Who can use the software and what can they do?

Start with the proposed change. Which people should gain access, to what, and for how long? If someone forwards a link or leaves the team, what should still work?

Use only authorized, read-only records. Leave settings untouched. Do not visit app links, try accounts, trigger jobs, or collect credentials. Refer to private links by purpose. Official documentation reviewed December 23, 2026 describes available controls. Plans, settings and deployed versions vary. Verify changeable behavior in current first-party docs using generic queries when permitted. Otherwise state the limitation.

## Follow the work across hosts

Use the relevant sections for each service. A page on Vercel might call an app on Railway that reads Supabase records. Name the owner of each part. A decision about the page alone leaves the other two unresolved.

| Decision | What to check |
| --- | --- |
| Who can change or release it? | Project roles, code contributors, publishing rights and approval requirements. |
| Who can open a preview? | Development and review links, sharing exceptions and whether previews use real records. |
| Who can reach production? | The active release, provider address, custom domains and audience for each. |
| What can a visitor do inside? | Which account or organization they represent and who can read, change, download or share each type of record and file. |
| What runs when nobody is signed in? | Each scheduled job or incoming event, whose permissions it uses, its destination and who can stop it. |

## If the owner names a platform

**ChatGPT Sites.** Compare the saved audience and named invitees in [Share](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites) with the [workspace permissions](https://help.openai.com/en/articles/20001338-managing-chatgpt-sites-for-your-workspace). Editors can inspect the live database and publish later versions after the owner's first publication. Does the reviewer need that authority? Distinguish opening the Site from signing in inside it. Visitor-connected apps require a Site private to the workspace and a visitor who belongs to it. An external invitation alone cannot do this. Where enabled, each visitor grants access to their own account. That approval does not extend to scheduled tasks. Check the published version separately from saved edits. A pasted table or bundled chart travels with the page, regardless of who can open the original source.

**Replit.** Separate project collaborators, [Private preview](https://docs.replit.com/core-concepts/project-editor/app-setup/development-urls) for the development address and [Publishing → Sharing](https://docs.replit.com/features/publishing/private-deployments) for the published app. Which audience took effect on the last completed publish? A pending request leaves that question open. Flag a proposed access change for release review because republishing also ships current project files.

**Vercel.** Match each domain to its [deployment and environment](https://vercel.com/docs/deployments/environments). Read the project's [Deployment Protection](https://vercel.com/docs/deployment-protection) method and scope, including exceptions and shared links. Standard Protection excludes production domains. A generated URL and the customer domain can lead to the same release with different access rules. A staged production build can use live services before customers see it.

## If another provider handles part of the work

- **[Cloudflare Pages](https://developers.cloudflare.com/pages/configuration/preview-deployments/) or [Netlify](https://docs.netlify.com/manage/security/secure-access-to-sites/password-protection/)**. Which previews, branch addresses and production domains does the visitor policy cover? If Cloudflare only routes traffic, identify the host behind it too.
- **[Railway](https://docs.railway.com/networking/public-networking) or [Render](https://render.com/docs/private-services)**. Which services accept internet traffic, which only talk privately and which run jobs without serving a page?
- **AWS, Azure or Google Cloud (GCP)**. Identify the exact service and account, subscription or project. Separate who can publish, who can call the service and what its role or service account can access.
- **[Firebase](https://firebase.google.com/docs/rules) or [Supabase](https://supabase.com/docs/guides/database/postgres/row-level-security)**. Ask which deployed rules limit each customer's records and [stored files](https://supabase.com/docs/guides/storage/security/access-control). Review the server's own permissions separately.
- **Self-hosted**. Who controls traffic to the server, signs users in, maintains the running version and owns recovery?
- **Unknown host**. Ask the release owner for the provider and a redacted record matching the active release to the customer address. Leave hosting unresolved if the only clue is the domain name.

## Say exactly what was checked

Label a saved setting as configured. Reserve verified live for a direct, dated observation of the specific behavior on the active release, address and role. A report, a successful build or an owner's session alone cannot establish another user's access. Name the exact result still needed and who can supply it. Leave any new live check for separate approval.

**Example.** A supplier needs to review a sample order. The team reports that the preview is private. The release record shows a restricted preview, but the data source is unknown. Hold the invitation until the app owner confirms which sample records the supplier can see and that all of them are fictional. If the supplier only needs to comment on wording, a redacted screenshot would meet the need.
