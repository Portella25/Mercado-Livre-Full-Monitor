/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  swcMinify: true,
  images: {
    domains: ['api.mercadolibre.com', 'localhost'],
  },
};

export default nextConfig;