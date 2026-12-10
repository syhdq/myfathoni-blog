import { getCollection } from 'astro:content';

export const getPosts = async () =>
  (await getCollection('posts')).sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());

export const isoDate = (d: Date) => d.toISOString().slice(0, 10);

export const formatDate = (d: Date) =>
  d.toLocaleDateString('id-ID', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });

export const categoryUrl = (c: string) => `/kategori/${c.toLowerCase()}/`;
