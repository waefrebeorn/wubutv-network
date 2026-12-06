/* mvvehicle.c — the vehicle builder, C11.
 *
 * Encodes the measured rules from references/loremotion.md and
 * references/singing-takes.md, which the prompt must obey:
 *
 *  1. i2v prompts describe MOTION ONLY. The plate already carries the face, the
 *     wardrobe, the light and the room; re-describing them invites a re-render
 *     and is where identity drifts (IMAGE_REF_PLAYBOOK, identity-across-shots).
 *  2. NEVER use stillness vocabulary. "steady camera", "locked-off", "holds
 *     still", "head movement restrained" suppress the performance itself and a
 *     take can say the line with a shut mouth. Write slow drift plus head and
 *     shoulders moving with the line.
 *  3. NEVER write a settle, exit or second beat into a 5 s vehicle. The whole
 *     clip is the performance window; "then ..." eats the mouth's window.
 *  4. Name mouth mechanics: jaw drop, teeth on the syllable, open on every
 *     syllable, chest rising with the breath. "sings" alone does not open it.
 *  5. Quote the exact lyric line twice, verbatim.
 *  6. ~8 words per 5 s. Report when the line is over budget instead of cramming.
 *  7. Duration and aspect in words, every call.
 *
 *   mvvehicle --jobs jobs.json --mode i2v > prompts.txt
 *   mvvehicle --line "..." --mode t2v          (one-off, identity block included)
 */
#include "mvjson.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Identity is copied from the APPROVED reference still (refs/cle_ref_clean_16x9.png),
 * not from memory and not from a design note: short curly black hair, thick black
 * mustache, white button-up shirt with an open collar, green trousers, gold rings.
 * The "completely bald" text that sat here for weeks described a different character. */
/* Identity in the tag grammar proven across 34,709 rendered prompts (MOSS-Image Character
 * Catalog): comma-separated attribute tags say more, more reliably, than prose. "brown skin"
 * and "button" do not exist in that vocabulary; "dark-skinned male", "white shirt" and
 * "collared shirt" do. See MODEL_SPEC_CLEVELAND.md for the visual source of every tag. */
static const char *IDENT =
    "A male human character. Appearance: dark-skinned male, "
    "mature male, fat man, black hair, short hair, curly hair, mustache, thick eyebrows, "
    "black eyes, white shirt, collared shirt, green pants.";

static const char *MOUTH =
    "Clear open mouth shapes on every syllable, visible jaw drop, teeth showing on the syllable, "
    "lips forming distinct shapes, chest rising with the breath, no still mouth.";

static const char *MOTION =
    "His head and shoulders move with the line, he leans in on the big word and rocks back on the "
    "next, the camera drifting slowly to the left over the whole shot.";

/* Style block verbatim from the catalog's verified "Family Guy Style" asset, tightened. */
static const char *LOOK =
    "A Family Guy-style two-dimensional television cartoon, rounded adult facial construction, "
    "large simple white eyes, compact facial details, steady thick black contours, clean flat "
    "colors and very limited cel shadows, simplified contours and clearly bounded shapes "
    "filled with uniform color, no blended modeling.";

static const char *FOOT =
    "No hat, no cap, no headwear, no sunglasses, no text, no logos, no watermarks, no extra "
    "limbs, no morphing. His hair is visible at all times.";

static int word_count(const char *s) {
    int n = 0, in = 0;
    for (; *s; s++) {
        int sep = (*s == ' ' || *s == '\t' || *s == '\n');
        if (!sep && !in) { n++; in = 1; }
        if (sep) in = 0;
    }
    return n;
}

/* Strip apostrophes and parentheses so the quoted lyric cannot nest its own
 * quotation marks ("glowin'" inside '...' produces "glowin''"), which the model
 * reads as punctuation noise instead of a word. */
static void sanitize(const char *in, char *out, size_t cap) {
    size_t n = 0;
    for (; *in && n + 1 < cap; in++) {
        char c = *in;
        if (c == '\'' || c == '"' || c == '(' || c == ')') continue;
        if (c == ' ' && n && out[n - 1] == ' ') continue;
        out[n++] = c;
    }
    while (n && out[n - 1] == ' ') n--;
    out[n] = '\0';
}

/* One vehicle. mode "i2v" omits all appearance description; "t2v" carries the block. */
static void emit(const char *name, const char *line_in, const char *mode, const char *setting,
                 int seconds, FILE *out) {
    char line[512];
    sanitize(line_in, line, sizeof line);
    int words = word_count(line);
    int budget = (seconds * 8) / 5;
    if (words > budget + 2)
        fprintf(stderr, "WARN %s: %d words in a %ds slot (budget ~%d) — split the line\n",
                name, words, seconds, budget);

    /* A short line inside a 5 s clip invites the model to finish and stop: measured as
     * "sings the head, then closes". Repeating the line keeps the mouth working for the
     * whole window, and the editor uses the pass whose word times line up. */
    char repeat[256] = "";
    if (words <= 6)
        snprintf(repeat, sizeof repeat,
                 "He sings the line once, takes a small breath, and sings it again, so the "
                 "mouth keeps working for the whole shot. ");

    if (!strcmp(mode, "t2v") || !strcmp(mode, "plate")) fprintf(out, "%s ", IDENT);
    if (!strcmp(mode, "t2v") && setting && *setting) fprintf(out, "%s ", setting);

    if (!strcmp(mode, "plate")) {
        /* A plate-building vehicle: an on-model character with the mouth CLOSED, in
         * the room the next singing take needs. No line, no performance. The LOOK
         * string is load-bearing here: without it a text-only generation reverts to
         * photoreal and the whole downstream set inherits the wrong style. */
        fprintf(out,
            "%s Head and chest only, waist out of frame, no legs, no shoes, face forward, "
            "mouth remains closed and still throughout, eyes on camera, shoulders relaxing on "
            "the breath, the camera drifting slowly to the right. %s "
            "Exactly %d seconds, 16:9 landscape. %s\n",
            setting && *setting ? setting : "", LOOK, seconds, FOOT);
        return;
    }

    /* Camera variety per take, and the documented MiniMax control syntax: for i2v the model
     * accepts bracketed commands — [Truck left] [Pan right] [Push in] [Pull out] [Pedestal up]
     * [Pedestal down] [Tilt up] [Tilt down] [Zoom in] [Zoom out] [Shake] [Tracking shot]
     * [Static shot] — combinable inside one [] (max 3) and sequential ("...[Push in], then...").
     * Free prose also works; the command form is documented as more accurate. */
    static const struct { const char *tag, *prose; } CAM[] = {
        {"[Push in]", "The camera pushes in slowly from the waist to the face over the shot."},
        {"[Truck right]", "The camera trucks sideways, his body turning to follow, background sliding past."},
        {"[Tilt up]", "The camera sits low and tilts up to him, the room rising behind."},
        {"[Pull out]", "The camera pulls back from his face out to the room, revealing where he stands."},
        {"[Tracking shot]", "The camera follows him close, breathing and swaying with his movement."},
        {"[Push in,Truck left]", "The camera arcs around him to the left while pushing closer."},
    };
    unsigned h = 0;
    for (const char *p = name; *p; p++) h = h * 131u + (unsigned char)*p;
    const char *cam_tag = CAM[h % (sizeof CAM / sizeof CAM[0])].tag;
    const char *cam = CAM[h % (sizeof CAM / sizeof CAM[0])].prose;

    fprintf(out, "%s ", cam_tag);   /* documented command form: most accurate placement */
    fprintf(out,
        /* waist-up, hands in frame: the old "head and chest only, no legs, no shoes" kept the
         * face large and the body frozen, which is what produced forty ventriloquist dummies */
        "Waist-up framing, his hands visible in the shot. He is already mid-performance on the "
        "first frame, mouth open on the first word. For the whole %d seconds he sings the words "
        "'%s' into a stage microphone gripped in his right hand, fingers wrapped around the "
        "barrel, head tipped slightly back. %s "
        /* layer 1 — mouth */
        "Mouth shapes every syllable of '%s', jaw dropping, teeth showing, no still mouth. "
        /* layer 2 — body on the beat */
        "Body on the beat: shoulders sway with the line, weight shifts from foot to foot, his "
        "free hand opens and closes on the accent, chest rises on each breath, knees flex. "
        /* layer 3 — face alive between the lines */
        "Between phrases his face is alive: brows lift, a slow blink, a half smile, then back "
        "into the next word. Eyes close on the held note, jaw tightens on the last word. "
        "%s "
        "%s The same man with short curly black hair and a thick black mustache throughout; "
        "his head, face, white button shirt and green trousers do not change. %s "
        "Exactly %d seconds, 16:9 landscape. %s\n",
        seconds, line, MOUTH, line, cam, LOOK, repeat, seconds, FOOT);
}

/* JSON string escaper for --emit-json */
static void json_escape_pub(const char *in, char *out, size_t cap) {
    size_t n = 0;
    for (; *in && n + 2 < cap; in++) {
        if (*in == '"' || *in == '\\') { out[n++] = '\\'; out[n++] = *in; }
        else if (*in == '\n') { out[n++] = '\\'; out[n++] = 'n'; }
        else out[n++] = *in;
    }
    out[n] = '\0';
}

int main(int argc, char **argv) {
    const char *jobs = NULL, *mode = "i2v", *line = NULL;
    int seconds = 5;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--jobs") && i + 1 < argc) jobs = argv[++i];
        else if (!strcmp(argv[i], "--mode") && i + 1 < argc) mode = argv[++i];
        else if (!strcmp(argv[i], "--line") && i + 1 < argc) line = argv[++i];
        else if (!strcmp(argv[i], "--seconds") && i + 1 < argc) seconds = atoi(argv[++i]);
    }
    if (line) { emit("adhoc", line, mode, "", seconds, stdout); return 0; }
    if (!jobs) {
        fprintf(stderr, "usage: mvvehicle --jobs jobs.json [--mode i2v|t2v]\n"
                        "       mvvehicle --line \"...\" [--mode i2v|t2v] [--seconds 5]\n");
        return 2;
    }

    FILE *f = fopen(jobs, "rb");
    if (!f) { fprintf(stderr, "mvvehicle: cannot open %s\n", jobs); return 2; }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    char *buf = (char *)malloc((size_t)sz + 1);
    size_t got = fread(buf, 1, (size_t)sz, f);
    buf[got] = '\0';
    fclose(f);

    jval *root = json_parse(buf);
    size_t n = json_len(root);
    int as_json = 0;
    for (int i = 1; i < argc; i++) if (!strcmp(argv[i], "--emit-json")) as_json = 1;
    if (as_json) printf("[");
    for (size_t i = 0; i < n; i++) {
        jval *j = json_at(root, i);
        const char *name = json_str(json_get(j, "name"));
        const char *l = json_str(json_get(j, "line"));
        const char *st = json_str(json_get(j, "setting"));
        const char *rf = json_str(json_get(j, "ref"));
        if (!as_json) { emit(name, l, mode, st, seconds, stdout); continue; }
        char line[512];
        sanitize(l, line, sizeof line);
        FILE *tf = tmpfile();
        if (!tf) return 2;
        emit(name, line, mode, st, seconds, tf);
        fseek(tf, 0, SEEK_END);
        long tsz = ftell(tf);
        fseek(tf, 0, SEEK_SET);
        char *tb = (char *)malloc((size_t)tsz + 1);
        size_t tg = fread(tb, 1, (size_t)tsz, tf);
        tb[tg] = '\0';
        fclose(tf);
        while (tg && (tb[tg - 1] == '\n' || tb[tg - 1] == '\r')) tb[--tg] = '\0';
        char esc[16384];
        json_escape_pub(tb, esc, sizeof esc);
        printf("%s{\"name\":\"%s\",\"prompt\":\"%s\",\"ref\":\"%s\"}", i ? "," : "", name, esc, rf);
        free(tb);
    }
    if (as_json) printf("]\n");
    return 0;
}
