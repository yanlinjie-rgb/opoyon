const MAX_BYTES = 10 * 1024 * 1024;
const ALLOWED_EXT = ["xls", "xlsx", "csv", "pdf", "png", "jpg", "jpeg"];
const ALLOWED_MIME = new Set([
  "application/vnd.ms-excel",
  "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
  "text/csv",
  "application/csv",
  "application/pdf",
  "image/png",
  "image/jpeg"
]);

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": "no-store",
      "x-content-type-options": "nosniff"
    }
  });
}

export async function onRequestPost({ request, env }) {
  if (!env.BOM_BUCKET) {
    return json({ ok: false, error: "storage_not_configured" }, 503);
  }

  let form;
  try {
    form = await request.formData();
  } catch (err) {
    return json({ ok: false, error: "bad_request" }, 400);
  }

  const file = form.get("file");
  if (!file || typeof file === "string") {
    return json({ ok: false, error: "no_file" }, 400);
  }

  if (file.size === 0) return json({ ok: false, error: "empty_file" }, 400);
  if (file.size > MAX_BYTES) return json({ ok: false, error: "too_large" }, 413);

  const original = (file.name || "bom").toString();
  const ext = (original.split(".").pop() || "").toLowerCase();
  if (!ALLOWED_EXT.includes(ext)) return json({ ok: false, error: "bad_extension" }, 415);
  if (file.type && !ALLOWED_MIME.has(file.type)) return json({ ok: false, error: "bad_type" }, 415);

  const now = new Date();
  const yyyy = now.getUTCFullYear();
  const mm = String(now.getUTCMonth() + 1).padStart(2, "0");
  const id = crypto.randomUUID();
  const safeName = original
    .replace(/[^\w.\-]+/g, "_")
    .replace(/^[._]+/, "")
    .slice(-64) || `bom.${ext}`;

  const key = `bom/${yyyy}/${mm}/${id}/${safeName}`;

  try {
    await env.BOM_BUCKET.put(key, file.stream(), {
      httpMetadata: {
        contentType: file.type || "application/octet-stream",
        contentDisposition: `attachment; filename="${safeName}"`
      },
      customMetadata: {
        original,
        uploaded: now.toISOString(),
        ua: (request.headers.get("user-agent") || "").slice(0, 120)
      }
    });
  } catch (err) {
    return json({ ok: false, error: "write_failed" }, 500);
  }

  const { origin } = new URL(request.url);
  return json({
    ok: true,
    url: `${origin}/f/${key}`,
    name: safeName,
    size: file.size
  });
}

export async function onRequestOptions() {
  return new Response(null, {
    status: 204,
    headers: { "allow": "POST, OPTIONS" }
  });
}
