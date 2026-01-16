import asyncio
from contextlib import suppress
from aioconsole import ainput
import aiohttp
from prettytable import PrettyTable
import os


class ImageLoading:
	path = None
	results = []

	def __init__(self, link):
		self.link = link

	@classmethod
	def set_path(cls, path):
		cls.path = path

	async def process(self):

		if self.__class__.path is None:
			raise ValueError("Путь к папке не задан.")

		try:
			image_data = await download_image(self.link)

			file_name = self.link.split("/")[-1]  # Имя файла из ссылки
			save_path = f"{self.__class__.path}/{file_name}"
			await save_image(image_data, save_path)
			self.__class__.results.append((self.link, "Успех"))
		except Exception:
			self.__class__.results.append((self.link, "Ошибка"))


async def download_image(url):
	async with aiohttp.ClientSession() as session:
		async with session.get(url) as response:
			if response.status == 200:
				return await response.read()
			else:
				raise Exception(f"Ошибка при загрузке изображения: {response.status}")


async def save_image(image_data, save_path):
	with open(save_path, "wb") as file:
		file.write(image_data)


async def worker(queue):
	while True:
		image_url = await queue.get()
		image_loader = ImageLoading(image_url)
		await image_loader.process()
		queue.task_done()


async def iostream(queue):
	path = await ainput("Введите путь к папке: ")
	os.makedirs(path, exist_ok=True)
	ImageLoading.set_path(path)

	while True:
		image_url = await ainput()
		if not image_url:
			break
		await queue.put(image_url)


async def manager(queue, iostream_task, worker_task):
	await iostream_task
	print('Завершение работы')
	await queue.join()
	worker_task.cancel()
	with suppress(asyncio.CancelledError):
		await worker_task

	# Вывод таблицы с результатами

	table = PrettyTable()
	table.field_names = ["Ссылка", "Статус"]
	for link, status in ImageLoading.results:
		table.add_row([link, status])
	print(table)


async def main():
	queue = asyncio.Queue()

	# Создание задач
	worker_task = asyncio.create_task(worker(queue))
	iostream_task = asyncio.create_task(iostream(queue))
	manager_task = asyncio.create_task(manager(queue, iostream_task, worker_task))

	with suppress(asyncio.exceptions.CancelledError):
		await asyncio.gather(iostream_task, worker_task, manager_task)


if __name__ == "__main__":
	asyncio.run(main())
