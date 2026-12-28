import json
import urllib.request

from pathlib import Path

script_dir = Path(__file__).resolve().parent

# How to use
#
# 1. Point the target version's Swift source checkout root
#    This script uses the update-checkout-config.json file in the Swift source tree
#    as a Single-Source-Of-Truth of github module dependency.
SWIFT_SOURCE_ROOT = Path('/boot/home/src/swift-build/swift-haiku-build/swift').resolve() #script_dir / '../work-5.9/sources/swift'
# 2. Change the following release/tag name related update-checkout-config.json
#    to the version of Swift to build.
RELEASE_NAME_IN_CONFIG = 'release/6.2'
SWIFT_RELEASE_TAG_NAME = 'swift-6.2.4-RELEASE'
# 3. Run `python3 path/to/recipe_helper.py`
# 4. Block unused or unsupported dependency if it breaks the build.
BLOCKLIST = [
	# not used (use haiku pkg), strange release
	'cmake', 'icu', 'ninja',
	# not yet supported?
	'swift-atomics', 'swift-nio-ssl', 'swift-docc-render-artifact', 'swift-installer-scripts',
	'swift-integration-tests', 'swift-llvm-bindings', 'swift-numerics', 'swift-xcode-playground-support',
]
OVERRIDES = {
	'cmark': 'swift-6.2.4-RELEASE',
}
# 5. Update SHA256 checksums if you changed the versions to build.
SHA256 = {
	'swiftlang/indexstore-db': '0387f000a954a76c8e8eda5a09acaf57a49074cb7eb366916aa4146e140f718b',
	'swiftlang/llvm-project': '54c3b7e41d5c9e72c3b16436e80ddfe5bdde1f81f120fef37709849262435ec5',
	'swiftlang/sourcekit-lsp': '30b63dcb8931e1a674c12d8154e2fbe5a772d09c3ce32d4404fe7a3616ed9cd7',
	'swiftlang/swift': '8d9e622ba3bb39317d5d4c1c73ac90e88c0d14b89c53c70398bec751cacf736f',
	'swiftlang/swift-build': 'c9eec1944eb5c7ccd1d14ebddf22c8b8cc8dd68f0b5f66a0067c75244a55bc0c',
	'swiftlang/swift-cmark': '7d749840c43dd9cfe737944916a71b913b3f620fd6309e317b207e67ab5df5a1',
	'swiftlang/swift-corelibs-foundation': '434e35fa728b259e07bc053d21d1da5c1e7c138bb6d6c30b7ef8e3275a4b9eb5',
	'swiftlang/swift-foundation': '681490a149a2eb23d413ea0f2a54b4fa177b7173f910e83640b4f1677c41dd8d',
	'swiftlang/swift-foundation-icu': 'dde8f9385f171886522dd17ada9f9689781579b97626bb0b520658bf3bdbb8fb',
	'swiftlang/swift-corelibs-libdispatch': '4c6a469a6b2e6e0cebb54dcac8de2e347c1e7daa55c8908e333a1638df7d22cf',
	'swiftlang/swift-corelibs-xctest': '62c1b93a230d382adea9e8f37bfab0117de55046b449fceceba3ff9302dcd8ab',
	'swiftlang/swift-docc': 'c0cc87858a2490b668dcebd67f7ca04e774f5ff98c6ce43c06c902782ae003a8',
	'swiftlang/swift-docc-symbolkit': '5f14c0ee643e1e69c06e7f8abb6d4fff1726524c2d675aec3726059aeb76696d',
	'swiftlang/swift-driver': '0e4e8ecca3cf5cb337144b9dbdce7098679469900d09c90090a54ae13c336cc2',
	'swiftlang/swift-experimental-string-processing': 'f652265fe95b741f371bbaf9173b35aa76bfa14f6e4eb6a0a5ce1ad966532cdb',
	'swiftlang/swift-format': 'ef0f638231da43c63a618da08c525d158f0fdc2bfd80f73a664d30bc9a8b4e24',
	'swiftlang/swift-llbuild': '754ae472e523f4f5583a668a2bf2b3598692175785f1a742c423396239956b0d',
	'swiftlang/swift-lmdb': 'd6bc883d80291f64a00f0a3dbdc6e6da6162c5ae177b714b692ba5474a985944',
	'swiftlang/swift-markdown': '9acc1e1a71889332fe65d10f18855e9454d9b0a2263f932c40a40c1223201936',
	'swiftlang/swift-package-manager': 'd4c2ed8ffc840fe05b72129f765d39c8790541ddec454a54411d56f4c914642c',
	'swiftlang/swift-sdk-generator': 'eaa008c054314edeeb22fc6233b822df9a3257418b3bd823f352dbaf7fc1e701',
	'swiftlang/swift-stress-tester': 'c9eaf82f6b80f956faa3a10984c88d836197e3e7d7fab00d8a05e235ee6bb6a0',
	'swiftlang/swift-syntax': 'd5ad4e6e6cddfdfa6fbfdafe89cfd165f504e47cd474dcbed3ccea790a510f97',
	'swiftlang/swift-testing': '8c6deb7e1776f9d9a123ceb5645c59bb7a198c570c81d2f6985034f4f56519ff',
	'swiftlang/swift-toolchain-sqlite': 'bda949bc08770646937a93217a9ebdad78a81d15c9ce59f946710f912d4362a5',
	'swiftlang/swift-tools-support-core': '8c3407cc6e7d707c12386b5f2289780ed349013f8c821f8e15272491969c6469',
	'apple/swift-argument-parser': '6d3c2d76168a5131ea1714f6f15f4d5dda89e55b638fcb619745e30da55b6105',
	'apple/swift-asn1': 'ef64dfd704ffb2647daa5593c01e255353580227254a2573aa3343164253a648',
	'apple/swift-async-algorithms': 'a6d9b801171121ac6c23244dac8ff0172d2458446d4f945e73193860577f49aa',
	'apple/swift-certificates': '99b9851e8fea9ddba059ce038c42c586f7b5420a835c56d923aa863e5305cadc',
	'apple/swift-collections': 'a0f3164c4d1904c24ca10fb20a1a75a2868995f83b94fd1149768c7655a71430',
	'apple/swift-crypto': '2d87a855b0b6f40cef11613da692aa36697646803dd9b25366cce9eddd879d71',
	'apple/swift-log': '4e14963ab195a89bf409b995a9333fd6a4cf2b2b617f2984345589b1c84fca17'
	'apple/swift-nio': 'd04749d96b62b9ccb7ee1e71ca5e61742718ca7fb88a504b8614428fe7f82119',
	'apple/swift-system': '55e17ca4b5730fddfac8c29cfa381376639c7dcc190bbd887b3365f2bcd7160b',
	'swiftwasm/WasmKit': '4514ef3b6c39bd728c86f626ac7bc94cc1e4e4c4d7004b47481b9ec2bc9a39a8',
	'jpsim/Yams': '8b85c226bf7db141a853abae576a4966d2b82d0180f63d3da5d91988beac9bf1',
	'curl/curl': '27c723f623aec9500f1bffbf8bf0cfa06a2b0d147265b344d3181f9e1b9de7bd',
	'gnome/libxml2': 'cf2753336207666ed850ba606da4a3eb5f0aad955fa8d225dbb9506316b25319',
	'madler/zlib': '723a2acb2b616cab295948b7b3c05265222f97a6406e3856068158afc66a92ba',
	'microsoft/mimalloc': 'f706b0629db1399a1a179f996a5f9c945cea8f4c9fea5a661aff01b49f17759c',
	'WebAssembly/wasi-libc': '9f557e81f7622cbf51b59eaf2d2ebceaa74eb745c4e557dbb5a01e9a36142040',
}

def main():
	config_items = []
	update_checkout_config_json = SWIFT_SOURCE_ROOT / 'utils/update_checkout/update-checkout-config.json' 
	with open(update_checkout_config_json) as json_file:
		checkout_config = json.load(json_file)
		gh_repos = checkout_config['repos']
		target_branch = checkout_config['branch-schemes'][RELEASE_NAME_IN_CONFIG]['repos']
		for (repoid, tag) in target_branch.items():
			owner_repo = gh_repos[repoid]['remote']['id']
			if tag.endswith(RELEASE_NAME_IN_CONFIG):
				tag = SWIFT_RELEASE_TAG_NAME
			config_items.append(ConfigItem(repoid, owner_repo, tag))

	# cache to avoid rate limit
	# https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api?apiVersion=2026-03-10#primary-rate-limit-for-unauthenticated-users
	# > The primary rate limit for unauthenticated requests is 60 requests per hour.
	# https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api?apiVersion=2026-03-10#about-secondary-rate-limits
	# > - Make too many requests per minute. No more than 90 seconds of CPU time per 60 seconds of real time is allowed.
	# > - Make too many requests to a single endpoint per minute. No more than 900 points per minute are allowed for REST API endpoints, and no more than 2,000 points per minute are allowed for the GraphQL API endpoint.
	ghapi_cache = {}
	cache_modified = False
	cache_json_path = script_dir / 'ghapi_cache.json'
	with open(cache_json_path) as json_file:
		ghapi_cache = json.load(json_file)
	try:
		for item in config_items:
			if item.repoid in BLOCKLIST:
				continue
			tag_url = item.tag_url()
			if tag_url not in ghapi_cache:
				print(f'Fetching tag info for {tag_url}')
				with urllib.request.urlopen(tag_url) as g:
					tag_info = json.load(g)
					ghapi_cache[tag_url] = tag_info
					cache_modified = True
	finally:
		if cache_modified:
			with open(cache_json_path, 'w') as json_file:
				json.dump(ghapi_cache, json_file, indent=2)

	print('# Source URLs')
	n = 1
	for item in config_items:
		if item.repoid in BLOCKLIST:
			continue
		print(item.source_lines(ghapi_cache, n))
		n += 1
	
	print('# Prepare source directories')
	repoids = map(lambda x: x.repoid, config_items)
	repoids = list(filter(lambda x: x not in BLOCKLIST, repoids))
	chunk_size = 4
	chunks = [repoids[i:i + chunk_size] for i in range(0, len(repoids), chunk_size)]
	for i, chunk in enumerate(chunks):
		cmd = ' ' * 9
		if i == 0:
			cmd = 'mkdir -p '
		line = ' '.join(chunk)
		print(f'{cmd}{line} \\')

	print('# Place source files to required layout')
	n = 1
	for item in config_items:
		if item.repoid in BLOCKLIST:
			continue
		print(item.build_line(n))
		n += 1


class ConfigItem:
	def __init__(self, repoid, owner_repo, tag):
		self.repoid = repoid
		self.__owner_repo = owner_repo
		self.__tag = tag
		if repoid in OVERRIDES:
			self.__tag = OVERRIDES[repoid]
	
	def tag_url(self):
		git_ref = f'tags/{self.__tag}'
		return f'https://api.github.com/repos/{self.__owner_repo}/git/ref/{git_ref}'
	
	def source_lines(self, tag_infos, n):
		_n = f'_{n}'
		if n == 1:
			_n = ''
		checksum = 'todo'
		if self.__owner_repo in SHA256:
			checksum = SHA256[self.__owner_repo]
		commit = tag_infos[self.tag_url()]['object']['sha']
		tgz_prefix = self.__owner_repo.split('/')[1]
		return f'''\
srcGitRev{_n}="{commit}"
SOURCE_URI{_n}="https://github.com/{self.__owner_repo}/archive/$srcGitRev{_n}.tar.gz"
CHECKSUM_SHA256{_n}="{checksum}"
SOURCE_DIR{_n}="{tgz_prefix}-$srcGitRev{_n}"'''

	def build_line(self, n):
		if n == 1:
			n = ''
		return f'cp -rd $sourceDir{n}/* {self.repoid}'


if __name__ == '__main__':
	main()
