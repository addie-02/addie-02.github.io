source 'https://rubygems.org'

# Matches the Jekyll version and plugins used by GitHub Pages
# (includes jekyll, jekyll-feed, jekyll-gist, jekyll-paginate,
#  jekyll-sitemap, jekyll-redirect-from and jemoji).
gem 'github-pages', group: :jekyll_plugins

# Needed for `jekyll serve` on Ruby 3+
gem 'webrick', '~> 1.8'

# Silences a Faraday warning printed on every build
gem 'faraday-retry'

# Windows-only helpers (timezone data and file-watching)
platforms :windows, :jruby do
  gem 'tzinfo', '>= 1', '< 3'
  gem 'tzinfo-data'
end
gem 'wdm', '~> 0.2', platforms: [:windows]
