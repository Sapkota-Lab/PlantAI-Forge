# Database design (draft)

For issue #16. This is a first draft, so please suggest changes. We plan to use PostgreSQL, but UK ITS may limit which databases we can use (#6).

The database stores information about files and results. The images and videos themselves go in the storage folder.

```mermaid
erDiagram
    users ||--o{ uploads : adds
    uploads ||--o{ jobs : "is used in"
    jobs ||--o{ results : gives

    users {
        int id PK
        text name
        text email
        text role
        timestamp created_at
    }
    uploads {
        int id PK
        int user_id FK
        text sample_name
        text file_name
        text file_path
        timestamp created_at
    }
    jobs {
        int id PK
        int upload_id FK
        text tool
        text tool_version
        json settings
        text status
        json warnings
        text error
        text output_folder
        timestamp created_at
        timestamp finished_at
    }
    results {
        int id PK
        int job_id FK
        int object_number
        text name
        float value
        text unit
    }
```

PK is the row's own ID. FK is the ID of a row in another table.

## Tables

### users

One row per person. `role` is `member` or `admin`. There's no password column because we don't know yet if people will log in with their UK account (#13).

### uploads

One row per image or video. `sample_name` is what the researcher calls it, `file_name` is the original name, and `file_path` is where we saved it.

### jobs

One row each time someone runs a tool on an upload. Running it again with a different scale makes a new job, so old results are never overwritten.

- `tool_version`: the commit of the tool that was used
- `settings`: what the user entered, such as the scale and any points they marked. This is JSON because each tool needs different things.
- `status`: `waiting`, `running`, `done` or `failed`
- `warnings`: a list of messages to show with the results
- `error`: why the job failed, if it did
- `output_folder`: where the tool's preview images or videos are saved

The worker looks here for the oldest `waiting` job, runs it, and saves the results.

### results

One row per measurement. `object_number` is the seed number for TomatoSeedCV, and empty when the measurement is for the whole image or video.

## Example

Made-up numbers, to show how all three tools fit in the same `results` table:

| job_id | object_number | name | value | unit |
| --- | --- | --- | --- | --- |
| 1 | 1 | area | 7.2 | mm² |
| 1 | 2 | area | 6.8 | mm² |
| 2 | | leaf covered | 12.5 | % |
| 3 | | general movement | 0.04 | µm/s |

The CSV download is one job's rows from this table.

## Still to decide

- [ ] Can everyone in the lab see all results, or only their own? (#13)
- [ ] How long do we keep uploaded files, and can users delete them?
- [ ] Do we need to group uploads by experiment?
