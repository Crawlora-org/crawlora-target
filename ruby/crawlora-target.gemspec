require_relative "lib/crawlora/target/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-target"
  spec.version = Crawlora::Target::VERSION
  spec.summary = "Target API client for Crawlora (8 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Target API. Access product search and details, categories, filters, customer questions and reviews, and store discovery. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-target", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-target/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
