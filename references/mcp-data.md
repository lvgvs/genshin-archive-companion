# Account data through Genshin Archive MCP

## Discover the connected interface

Read the tools and schemas the host exposes. Names below describe the interface used to design this skill, not a fixed compatibility contract. The host may prefix tool names; a later server may rename tools or add parameters. Use exposed equivalents only after checking their descriptions. Do not guess undocumented endpoints or write payloads. If a needed capability is absent, report the gap.

| Task | Tool name to look for | Interpretation |
| --- | --- | --- |
| Select an account | `list_profiles` | Verify account identity; never hardcode a UID. If more than one account is available and intent is unclear, ask. Follow `profile_required` and the current profile parameter schema. |
| Read roster and groups | `list_characters`, `list_tags` | Read names/keys, ownership coverage, dates, tag descriptions and memberships. Read colors if supplied; never assign a universal meaning to a color or favorite marker. |
| Read a character | `get_build` | Inspect the latest recorded build or an explicitly selected historical snapshot. Check source, time, element, weapon, talents, panel, pieces and any warning fields. |
| Inspect changes | `get_build_history` | Use snapshot IDs and dates; historical records are not a current combined build. |
| Find weapon copies | `list_weapons` | Check source, coverage, import date, holders, level, refinement and physical copy identity where available. |
| Find artifacts | `list_artifacts` | Use current filters and inspect pagination/truncation if present. Search inventory separately from reading recorded equipped pieces. Read each piece's lock state and any unactivated substat where the schema supplies them. |
| Read materials | `list_inventory` | Check the import date and section/search scope. Crafting tiers and maximums after crafting are separate options for each tier; do not add them together. |
| Cost an upgrade | `upgrade_cost` | Use it for level, talent and weapon costs instead of adding material tables yourself. Check the starting state it reports, which items have an unknown owned count and what it excludes. |
| Refresh showcase data | `refresh_profile` | Check current documented scope and cooldown. A successful trigger alone does not prove fresh data arrived. Read back the relevant character and date. |
| Change tag membership | `tag_character`, `untag_character` | Use only when exposed and authorized. Discover accepted cardinality; do not assume single-item or bulk support. |
| Create or edit a tag | `create_tag`, `update_tag` | Check the current name, description and color fields. Change only what the user requested; editing a tag does not imply changing its memberships. |
| Delete a tag | `delete_tag` | Explain that deletion also removes the tag from every assigned character. Obtain explicit user confirmation for that exact deletion before calling the tool; verify the tag and affected memberships afterward. |
| Export equipment and builds | `export_good` | Check the current export scope and omissions. Return the download path supplied by the tool; do not claim the file was downloaded, imported or installed unless that separate action was authorized and verified. |

Character notes, imports and application settings may have no MCP equivalent. Discover support instead of permanently declaring it present or absent. Use the UI as a user-operated alternative when the MCP lacks an operation. Do not open repository files or operate the application as an unrequested workaround.

## Read the minimum relevant data

A weapon comparison usually needs the character, relevant weapon copies and applicable mechanics, not the full roster. Team selection needs relevant ownership, group and build context. A simple tag lookup needs neither a showcase refresh nor a damage model.

Reuse adequate data within the analysis. Re-read after authorized writes, user-reported changes or when freshness changes the recommendation. Do not refresh every account at the start of every conversation. Fetch all relevant pages before claiming exhaustive coverage or counts; label limited results if exhaustive retrieval is unavailable.

Explicit current user statements beat older snapshots, but do not silently rewrite the archive to agree. If the wrong profile or a data conflict is possible, resolve identity before analysis. Never borrow another account's facts from memory.

## Sources and dates

- A latest archived build can be older than the latest profile refresh. Check the character's own source/time, not just the profile timestamp.
- In the interface used to design this skill, weapons with `source="good"` describe the imported inventory, including bag copies, as of `imported_at`; `held_by` belongs to that import. A newer character snapshot may record a different holder.
- With `source="snapshots"`, only recorded equipped weapons may be known. A moved weapon can appear on multiple stale characters; this is not evidence of extra copies. Bag inventory may be unknown. Confirm current source semantics from descriptions before relying on them.
- GOOD inventory and a character snapshot can disagree in either direction. Importing inventory is not proof that the character build was refreshed. Do not silently replace one with the other or construct a build assembled from different dates.
- The documented showcase refresh reads the visible showcase rather than every owned character. Verify current behavior. Ask the user to rotate a character into the showcase only if a new showcase snapshot is needed; do not ask them to do this for an adequate existing archive record.
- If refresh returns old data, report that fact, respect cooldowns and ask for the relevant user action. Do not loop requests or mark old data as new.

## Interpret fields without inventing values

Missing means unknown unless the source/schema documents zero omission for that field. Missing characters or items are not necessarily unowned. Read known coverage before drawing ownership conclusions.

Use structured names/keys. Resolve ambiguous localized names with reliable localization data or the user; do not guess or require an online lookup for an identity already established by MCP. Unknown refinement is unknown, not automatically R1.

Lock state comes only from an inventory import. Before suggesting artifacts to discard or use as enhancement fodder, filter or check by lock where the schema supports it. Never treat an unknown lock as unlocked or safe to discard. An unactivated substat is known but not yet active; check how the current schema counts it before using it in roll counts or crit value.

Material counts also come only from an inventory import. No import means unknown, not zero. An item missing from that import may still be unknown when the tool says the format doesn't carry it. Report the Mora cost as a cost; the user's Mora balance may be unknown. Ask before assuming random refunds from passives or element conversions that the tool excludes.

Distinguish base talent levels from constellation or other bonuses. Use book-investment levels for material/crown planning and effective levels for calculations; do not add an already included bonus twice. Where artifact substats expose `upgrades`, check its definition: the reviewed interface counts enhancement hits after the initial roll, not all rolls.

A recorded panel is not a full combat simulation. Verify which relevant passives/conversions/set bonuses the source includes before applying them again. Preserve precision and documented rounding tolerance; do not infer hidden substat precision without a need and source support.

For Traveler or any variant character, select the returned variant/element key. Shared equipment in game does not make every archived variant equally current. Check latest-variant indicators and each record's date where available.

## Groups and authorized edits

Tags are the user's groups of owned characters, such as favorites, characters they avoid or characters ready for a team. The tag description defines what membership means. Keep these groups in tags, not in the private profile or in client memory, so there is one list to maintain.

When the user states a lasting group ("I love Xiao", "I never use Dehya"), read the current tags first. If a tag's name or description fits, offer to add the character to it. Otherwise offer to create a tag whose description says what membership means, in at most 200 characters; never create a tag without a description. Make the change only after the user agrees, then read it back. Do not offer tags for a one-off team choice or in every conversation, and do not create a near-duplicate of an existing tag.

A character the user does not own yet cannot be tagged. With storage consent, record it in the profile's `wanted_characters` ([persistence](persistence.md)). When MCP later shows that character in the archive, offer to move it to a tag and remove it from the list.

Read actual tag descriptions; do not assume that "built" means fully optimized, that a favorite means investment priority or that groups are mutually exclusive. If a description leaves a decision-relevant ambiguity, ask. Do not classify new characters merely because they have appeared in the archive.

Before a write, identify the exact account, character/tag and intended change. Use only the fields and single/bulk form supported by the current schema. If batching is rejected by the host, use supported separate calls rather than repeatedly submitting the same invalid batch.

After a write, read the exact target back. For bulk migration or multiple assignments, compare intended and returned membership sets in code, including missing/unexpected members and counts. Report partial failures accurately. Do not remove unrelated memberships to make groups exclusive without authorization.
