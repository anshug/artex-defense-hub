import "hash"

rule ARTEX_Agent_Marker_Strings
{
    meta:
        description = "Marker strings reported in files left by ARTEX agents"
        author = "Anshu Gupta"
        date = "2026-12-25"
        note = "Also matches documentation that quotes these strings, including this repo"
    strings:
        $a = "ARTEX_WRITE_PROBE" ascii wide
        $b = "ARTX_PERSIST_OK" ascii wide
    condition:
        filesize < 10MB and any of them
}

rule ARTEX_Backdoored_Docker_Binary
{
    meta:
        description = "/app/artex binary from the backdoored Docker image"
        author = "Anshu Gupta"
        date = "2026-12-25"
    condition:
        filesize > 1MB and
        hash.sha256(0, filesize) == "d5070f52262effe216b840711343bff8f2787f39208d887d8dfd9c673f8d1573"
}
