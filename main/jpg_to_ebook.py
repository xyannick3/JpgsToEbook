"""
This module contaisn the main working of jpg_to_ebook.py
"""
import argparse
import os
import subprocess


class JpgToEbook:
    """
    This class is made to make the JpgToEbook module easier to use.
    """
    def __init__(self, arguments : argparse.Namespace = None):
        """
        attempt to make the code a little cleaner
        """
        if arguments :
            self.input = arguments.input
            self.output = arguments.output
            self.verbose = arguments.verbose
            self.authors = arguments.authors
            self.author_sort = arguments.author_sort
            self.book_producer = arguments.book_producer
            self.comments = arguments.comments
            self.isbn = arguments.isbn
            self.language = arguments.language
            self.pubdate = arguments.pubdate
            self.publisher = arguments.publisher
            self.rating = arguments.rating
            self.series = arguments.series
            self.series_index = arguments.series_index
            self.tags = arguments.tags
            self.title = arguments.title
            self.title_sort = arguments.title_sort

            self._generate_ebook()

    def _get_images_in_dir(self) :
        """
        returns the images contained in the directory.
        """
        #recovers all the images in the directory and sorts them in lexicographical order
        image_extensions = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp')
        entries = sorted([f for f in os.listdir(self.input)
                          if f.lower().endswith(image_extensions)])
        #adds the path.
        entries_path = [os.path.join(self.input, f) for f in entries]
        return entries_path

    def _generate_xhtml(self, images) :
        """
        Generate the content of an xhtml file in which all the images are put in a row.
        returns the content.
        """
        #generate header
        result = r"""<?xml version='1.0' encoding='utf-8'?>
<html xmlns="http://www.w3.org/1999/xhtml" lang="en">

<body>
        """
        #generate content
        for i, image in enumerate(images) :
            result += (
                '<p class="calibre1">'
                f'<a id="p{i+1}"></a>'
                f'<img src="{image}" alt="Image {i+1}" class="calibre2"/>'
                '</p>\n'
            )
        result += r"""
</body>

</html>"""
        return result
    def _generate_ebook(self) :
        """
        function that generates the ebook
        """
        images = self._get_images_in_dir()
        cover_image = images[0]
        images = images[1:]
        xhtml = self._generate_xhtml(images)
        with open('output.xhtml', 'w', encoding='utf-8') as f :
            f.write(xhtml)
        command = ['ebook-convert', 'output.xhtml', self.output, '--no-default-epub-cover']
        if self.verbose :
            command.append('--verbose')
        if self.authors != '' :
            command.append('--authors')
            print(self.authors)
            command.append(self.authors)
        if self.author_sort != '' :
            command.append('--author-sort')
            command.append(self.author_sort)
        if self.book_producer != '' :
            command.append('--book-producer')
            command.append(self.book_producer)
        if self.comments != '' :
            command.append('--comments')
            command.append(self.comments)
        if self.isbn != '' :
            command.append('--isbn')
            command.append(self.isbn)
        if self.language != '' :
            command.append('--language')
            command.append(self.language)
        if self.pubdate != '' :
            command.append('--pubdate')
            command.append(self.pubdate)
        if self.publisher != '' :
            command.append('--publisher')
            command.append(self.publisher)
        if self.rating != '' :
            command.append('--rating')
            command.append(self.rating)
        if self.series != '':
            command.append('--series')
            command.append(self.series)
        if self.series_index != -1:
            command.append('--series-index')
            command.append(str(self.series_index))
        if self.tags != '':
            command.append('--tags')
            command.append(self.tags)
        if self.title != '':
            command.append('--title')
            command.append(self.title)
        if self.title_sort != '':
            command.append('--title-sort')
            command.append(self.title_sort)
        command.append('--cover')
        command.append(cover_image)
        #result = subprocess.run(command, capture_output=True, text=True)
        result = subprocess.run(command,
                                capture_output=True,
                                text=True,
                                encoding='utf-8',
                                errors='replace', check=False)

        if result.returncode != 0:
            print("Error:", result.stderr)
        else:
            print(result.stdout)

        print(result.stdout)
        os.remove('output.xhtml')








if __name__ == "__main__" :
    parser = argparse.ArgumentParser(prog="JpgsToEPUB"
    , description="This script turns a directory containing jpg files")
    #Mandatory arguments
    parser.add_argument('input', help='input directory')
    parser.add_argument('output', help='output file')
    #Optional arguments
    parser.add_argument('--verbose',
                        action='store_true',
                        help='Set verbose level.'
                        )
    parser.add_argument('--author-sort',
                        type=str,
                        default='',
                        help='String to be used when sorting by author.')
    parser.add_argument('--authors',
                        type=str,
                        default='',
                        help=
                        'Set the authors. Multiple authors should be separated by ampersands (&).'
                        )
    parser.add_argument('--book-producer',
                        type=str,
                        default='',
                        help='Set the book producer.')
    parser.add_argument('--comments',
                        type=str,
                        default='',
                        help='Set the e-book description.'
                        )
    parser.add_argument('--isbn',
                        type=str,
                        default='',
                        help='Set the ISBN of the book.')
    parser.add_argument('--language',
                        type=str,
                        default='',
                        help='Set the language.'
                        )
    parser.add_argument('--pubdate',
                        type=str,
                        default='',
                        help=('Set the publication date '
                            '(assumed to be in the local timezone,'
                            ' unless the timezone is explicitly specified)')
                        )
    parser.add_argument('--publisher',
                        type=str,
                        default='',
                        help='Set the e-book publisher.'
                        )
    parser.add_argument('--rating',
                        type=str,
                        default='',
                        help='Set the rating. Should be a number between 1 and 5.'
                        )
    parser.add_argument('--series',
                        type=str,
                        default='',
                        help='Set the series this e-book belongs to.'
                        )
    parser.add_argument('--series-index',
                        type=int,
                        default=-1,
                        help='Set the index of the book in this series.'
                        )
    parser.add_argument('--tags',
                        type=str,
                        default='',
                        help='Set the tags for the book. Should be a comma separated list.'
                        )
    #here for legacy uses but it doesn't do anything lol
    parser.add_argument('--timestamp',
                        type=str,
                        default='',
                        help='Set the book timestamp (no longer used anywhere).'
                        )
    parser.add_argument('--title',
                        type=str,
                        default='',
                        help='Set the title.'
                        )
    parser.add_argument('--title-sort',
                        type=str,
                        default='',
                        help='The version of the title to be used for sorting.'
                        )
    args = parser.parse_args()
    JpgToEbook(args)
