<script setup>
// 1. データの取得（183直書き）
const { data: books, refresh, pending } = await useFetch('http://192.168.2.159:8000/api/books/')

// 2. 登録用のデータ
const newBook = ref({ title: '', author: '', review: '' })

// 3. 本を登録する処理
const addBook = async () => {
  // 1. 入力チェック（空っぽやったら止める）
  if (!newBook.value.title || !newBook.value.author) {
    alert('タイトルと著者は入力してな！')
    return
  }

  try {
    // 2. 送信処理（159のIPでPOST）
    await $fetch('http://192.168.2.159:8000/api/books/', {
      method: 'POST',
      body: newBook.value
    })

    // 3. 成功したら入力欄をリセットして画面を更新
    newBook.value = { title: '', author: '', review: '' }
    await refresh() // データの再読み込みを待つ
    alert('保存できたで！')

  } catch (err) {
    // 4. 万が一エラーが出たら教えてくれるようにする
    console.error('保存エラーや：', err)
    alert('保存に失敗してもうた。Django（サーバー）が動いてるか確認してな！')
  }
}

// 4. 本を削除する処理
const deleteBook = async (id) => {
  if (!confirm('ホンマにこの本、消してええの？')) return

  await $fetch(`http://192.168.2.183:8000/api/books/${id}/`, {
    method: 'DELETE'
  })
  refresh() // 画面更新
}
</script>

<template>
  <div class="max-w-4xl mx-auto p-4">
    <h1 class="text-3xl font-bold text-center mb-8">📖 coney's Reading Log</h1>

    <div class="bg-gray-100 p-6 rounded-xl mb-10 shadow-inner">
      <h2 class="text-xl font-bold mb-4 text-gray-700">新しい本を登録する</h2>
      <div class="grid grid-cols-1 gap-4">
        <input v-model="newBook.title" placeholder="タイトル" class="p-2 rounded border" />
        <input v-model="newBook.author" placeholder="著者" class="p-2 rounded border" />
        <textarea v-model="newBook.review" placeholder="感想" class="p-2 rounded border h-24"></textarea>
        <button @click="addBook" class="bg-blue-600 text-white font-bold py-2 rounded hover:bg-blue-700 transition">
          本を保存する
        </button>
      </div>
    </div>

    <div v-if="pending" class="text-center py-10 text-gray-500">読み込み中や...</div>
    <div v-else>
      <BookCard 
        v-for="book in books" 
        :key="book.id" 
        :book="book" 
        @delete="deleteBook"
      />
    </div>
  </div>
</template>
