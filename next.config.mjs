/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Notes, code and dataset lists are read from content/ at build time.
  outputFileTracingIncludes: { "/**": ["./content/**/*"] },
};

export default nextConfig;
