import rss from "@astrojs/rss";

function parseDate(str) {
  if (!str) return undefined;
  const [m, d, y] = str.split("/");
  if (!m || !d || !y) return undefined;
  return new Date(`${y}-${m.padStart(2, "0")}-${d.padStart(2, "0")}`);
}

export async function GET(context) {
  const files = import.meta.glob("./chattanooga/guides/*.mdx");
  const items = [];

  for (const [path, getModule] of Object.entries(files)) {
    const mod = await getModule();
    const fm = mod.frontmatter;
    if (!fm?.published || !fm?.title) continue;
    const slug = path.replace("./chattanooga/guides/", "").replace(".mdx", "");
    items.push({
      title: fm.seoTitle || fm.title,
      description: fm.seoDescription || fm.description || "",
      link: `/chattanooga/guides/${slug}/`,
      pubDate: parseDate(fm.originalDate),
    });
  }

  return rss({
    title: "Things Happening — Chattanooga",
    description: "Local events and guides for Chattanooga, TN.",
    site: context.site,
    items,
    customData: `<language>en-us</language>`,
  });
}
