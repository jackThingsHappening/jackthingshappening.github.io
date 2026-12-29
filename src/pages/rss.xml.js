import rss, { pagesGlobToRssItems } from "@astrojs/rss";

export async function GET(context) {
  return rss({
    title: "Things Happening — Chattanooga",
    description: "Local events and guides for Chattanooga, TN.",
    site: context.site,
    items: await pagesGlobToRssItems(
      import.meta.glob("./chattanooga/guides/*.mdx")
    ),
    customData: `<language>en-us</language>`,
  });
}
