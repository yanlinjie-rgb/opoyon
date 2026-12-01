function decodeSegment(seg) {
  try {
    return decodeURIComponent(seg);
  } catch (err) {
    return seg;
  }
}

export async function onRequestGet({ params, env }) {
  if (!env.BOM_BUCKET) {
    return new Response("Storage is not configured.", { status: 503 });
  }

  const parts = Array.isArray(params.path) ? params.path : [params.path];
  const key = parts.filter(Boolean).map(decodeSegment).join("/");

  if (!key.startsWith("bom/") || key.includes("..")) {
    return new Response("Not found.", { status: 404 });
  }

  const object = await env.BOM_BUCKET.get(key);
  if (!object) return new Response("Not found.", { status: 404 });

  const headers = new Headers();
  object.writeHttpMetadata(headers);

  const filename = key.split("/").pop() || "bom";
  headers.set("content-disposition", `attachment; filename="${filename.replace(/"/g, "")}"`);
  headers.set("cache-control", "private, max-age=0, no-store");
  headers.set("x-robots-tag", "noindex, nofollow, noarchive");
  headers.set("x-content-type-options", "nosniff");

  return new Response(object.body, { status: 200, headers });
}
